// Biblioteca de cenas 3D da Pinciara Imóveis Exclusivos para vídeos HyperFrames (9:16).
// Tudo é função do tempo: renderAt(t) desenha o quadro de t segundos, sem relógio nem Math.random.
import * as THREE from 'three';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { LOGO_SVG } from './logo-svg.js';

// ---------- Marca (manual de identidade, cores RGB para tela) ----------
export const COR = {
  ouro: 0xffbb00,     // cor predominante
  laranja: 0xd46e00,  // fim do degradê dourado (FFBB00 -> D46E00)
  grafite: 0x333333,
  preto: 0x050505,
  branco: 0xf4f2ee,
};
export const CSS = { ouro: '#FFBB00', laranja: '#D46E00', grafite: '#333333', preto: '#050505', branco: '#F4F2EE' };
export const LARGURA = 1080, ALTURA = 1920;

// ---------- Utilidades determinísticas ----------
export function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export const clamp01 = (x) => Math.min(1, Math.max(0, x));
export const fase = (t, a, b) => clamp01((t - a) / (b - a)); // 0..1 entre os segundos a e b
export const ease = {
  saida: (x) => 1 - Math.pow(1 - x, 3),
  suave: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
  volta: (x) => { const c1 = 1.2, c3 = c1 + 1; return x <= 0 ? 0 : 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); },
};

// ---------- Financiamento (para temas SAC x Price) ----------
// Juros mensais em fração (0.008 = 0,8% a.m.). Retorna a parcela de cada mês (1..n).
export function parcelasSAC(valor, jurosMes, meses) {
  const amort = valor / meses;
  return Array.from({ length: meses }, (_, k) => amort + (valor - amort * k) * jurosMes);
}
export function parcelasPrice(valor, jurosMes, meses) {
  const p = (valor * jurosMes) / (1 - Math.pow(1 + jurosMes, -meses));
  return Array.from({ length: meses }, () => p);
}
export const jurosAnualParaMensal = (aa) => Math.pow(1 + aa, 1 / 12) - 1;
export const reais = (v) => 'R$ ' + Math.round(v).toLocaleString('pt-BR');

// ---------- Texturas (geradas em canvas, com semente fixa) ----------
function texturaMarmore(escuro, seed) {
  const n = 1024, c = document.createElement('canvas');
  c.width = c.height = n;
  const g = c.getContext('2d'), r = rng(seed);
  g.fillStyle = escuro ? '#111111' : '#f2f0ec';
  g.fillRect(0, 0, n, n);
  for (let i = 0; i < 40; i++) {
    const x = r() * n, y = r() * n, rad = 60 + r() * 240;
    const gr = g.createRadialGradient(x, y, 0, x, y, rad);
    gr.addColorStop(0, escuro ? 'rgba(255,255,255,0.05)' : 'rgba(110,110,110,0.06)');
    gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr;
    g.fillRect(0, 0, n, n);
  }
  const veio = (largura, alfa, blur) => {
    g.save();
    g.filter = blur ? `blur(${blur}px)` : 'none';
    g.strokeStyle = escuro ? `rgba(230,230,230,${alfa})` : `rgba(60,60,60,${alfa})`;
    g.lineWidth = largura;
    g.beginPath();
    let x = r() * n, y = r() * n, ang = r() * Math.PI * 2;
    g.moveTo(x, y);
    for (let k = 0; k < 70; k++) { ang += (r() - 0.5) * 0.8; x += Math.cos(ang) * 16; y += Math.sin(ang) * 16; g.lineTo(x, y); }
    g.stroke();
    g.restore();
  };
  for (let i = 0; i < 12; i++) veio(1 + r() * 2.5, 0.3 + r() * 0.4, r() < 0.5 ? 0 : 1.5);
  for (let i = 0; i < 26; i++) veio(0.6, 0.15, 0);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.anisotropy = 8;
  return t;
}
function texturaFolhaDeOuro(seed) {
  const n = 512, c = document.createElement('canvas');
  c.width = c.height = n;
  const g = c.getContext('2d'), r = rng(seed);
  g.fillStyle = '#808080';
  g.fillRect(0, 0, n, n);
  g.filter = 'blur(1.5px)';
  for (let i = 0; i < 2500; i++) {
    const v = 90 + Math.floor(r() * 80);
    g.fillStyle = `rgb(${v},${v},${v})`;
    g.fillRect(r() * n, r() * n, 2 + r() * 10, 2 + r() * 10);
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
}

let _mat = null;
export function materiais() {
  if (_mat) return _mat;
  const bump = texturaFolhaDeOuro(11);
  _mat = {
    ouro: new THREE.MeshStandardMaterial({ color: COR.ouro, metalness: 0.6, roughness: 0.4, bumpMap: bump, bumpScale: 0.6 }),
    ouroLiso: new THREE.MeshStandardMaterial({ color: COR.ouro, metalness: 0.6, roughness: 0.35 }),
    laranja: new THREE.MeshStandardMaterial({ color: COR.laranja, metalness: 0.8, roughness: 0.45 }),
    marmoreEscuro: new THREE.MeshStandardMaterial({ map: texturaMarmore(true, 5), roughness: 0.3 }),
    marmoreClaro: new THREE.MeshStandardMaterial({ map: texturaMarmore(false, 9), roughness: 0.35 }),
    grafite: new THREE.MeshStandardMaterial({ color: COR.grafite, roughness: 0.6 }),
  };
  return _mat;
}

// ---------- Texto 3D como sprite (fonte da marca, cor exata) ----------
// fundo: cor de uma pílula atrás do texto (ex.: 'rgba(5,5,5,0.8)') para ler sobre outros objetos.
export function rotulo(texto, { tam = 72, cor = CSS.ouro, peso = 700, fonte = 'Montserrat', altura = 0.5, fundo = null } = {}) {
  const c = document.createElement('canvas'), g = c.getContext('2d');
  g.font = `${peso} ${tam}px ${fonte}, Arial, sans-serif`;
  const w = Math.ceil(g.measureText(texto).width) + tam, h = Math.ceil(tam * 1.4);
  c.width = w; c.height = h;
  g.font = `${peso} ${tam}px ${fonte}, Arial, sans-serif`;
  g.fillStyle = cor;
  if (fundo) { g.fillStyle = fundo; g.beginPath(); g.roundRect(0, 0, w, h, h / 2); g.fill(); g.fillStyle = cor; }
  g.textBaseline = 'middle';
  g.textAlign = 'center';
  g.fillText(texto, w / 2, h / 2);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, toneMapped: false, transparent: true }));
  s.scale.set((altura * w) / h, altura, 1);
  return s;
}

// ---------- Logo: só o símbolo (labirinto "P") em formas 2D ----------
// O SVG tem três caminhos: CRECI vertical, símbolo e nome. O símbolo fica entre x≈1700 e x≈5100 do viewBox.
export function formasDoSimbolo() {
  const dados = new SVGLoader().parse(LOGO_SVG);
  const formas = [];
  for (const p of dados.paths) for (const f of SVGLoader.createShapes(p)) {
    const b = new THREE.Box2().setFromPoints(f.getPoints());
    const cx = (b.min.x + b.max.x) / 2;
    if (cx > 1700 && cx < 5100) formas.push({ forma: f, caixa: b });
  }
  return formas;
}

// ---------- Palco: renderizador, ambiente e luz da marca ----------
export function criarPalco(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(LARGURA, ALTURA, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping; // preserva o tom do dourado da marca
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  const env = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  return { renderer, env };
}

// Tema por assunto: 'escuro' para dinheiro (financiamento, custos, impostos), 'claro' para o imóvel (planta, área, obra).
export const TEMAS = {
  escuro: { fundo: COR.preto, piso: 'marmoreEscuro', texto: CSS.branco, pilula: 'rgba(5,5,5,0.8)', serie2: 'marmoreClaro' },
  claro: { fundo: COR.branco, piso: 'marmoreClaro', texto: CSS.grafite, pilula: 'rgba(244,242,238,0.85)', serie2: 'grafite' },
};
export function novaCena(palco, { tema = 'escuro', piso, tamPiso = 140 } = {}) {
  const T = TEMAS[tema];
  const fundo = T.fundo;
  piso = piso ?? T.piso;
  const cena = new THREE.Scene();
  cena.background = new THREE.Color(fundo);
  cena.environment = palco.env;
  cena.environmentIntensity = 0.35;
  cena.fog = new THREE.Fog(fundo, 26, 60);
  const chave = new THREE.DirectionalLight(0xfff1d6, 1.8); // luz quente principal
  chave.position.set(5, 9, 6);
  chave.castShadow = true;
  chave.shadow.mapSize.set(2048, 2048);
  Object.assign(chave.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12, near: 1, far: 40 });
  chave.shadow.bias = -0.0005;
  const recorte = new THREE.DirectionalLight(0xbcd2ff, 0.8); // contraluz fria
  recorte.position.set(-6, 4, -6);
  cena.add(chave, recorte);
  if (piso) {
    const m = materiais()[piso].clone();
    m.map = m.map.clone();
    m.map.repeat.set(tamPiso / 8, tamPiso / 8);
    const chao = new THREE.Mesh(new THREE.PlaneGeometry(tamPiso, tamPiso), m);
    chao.rotation.x = -Math.PI / 2;
    chao.receiveShadow = true;
    cena.add(chao);
  }
  const camera = new THREE.PerspectiveCamera(38, LARGURA / ALTURA, 0.1, 100);
  return { cena, camera, chave, T };
}
const sombra = (o) => { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; };

// =====================================================================
// CENAS. Cada uma devolve { cena, camera, update(t) } com t local em segundos.
// =====================================================================

// Vinheta: as barras do símbolo sobem do mármore escuro, uma a uma; a câmera desce até ficar de frente.
export function vinheta(palco, { dur = 3, tema } = {}) {
  const { cena, camera, chave } = novaCena(palco, { tema });
  const formas = formasDoSimbolo();
  const tot = new THREE.Box2();
  formas.forEach((f) => tot.union(f.caixa));
  const escala = 2.2 / (tot.max.y - tot.min.y);
  const centro = tot.getCenter(new THREE.Vector2());
  const grupo = new THREE.Group();
  const pecas = formas
    .sort((a, b) => a.caixa.min.y - b.caixa.min.y)
    .map((f) => {
      const geo = new THREE.ExtrudeGeometry(f.forma, { depth: 120, bevelEnabled: true, bevelThickness: 12, bevelSize: 10, bevelSegments: 2 });
      geo.translate(-centro.x, -centro.y, 0);
      geo.scale(escala, -escala, escala); // SVG tem y para baixo
      const m = sombra(new THREE.Mesh(geo, materiais().ouro));
      grupo.add(m);
      return m;
    });
  grupo.position.y = 1.4;
  cena.add(grupo);
  return {
    cena, camera,
    update(t) {
      const p = t / dur;
      pecas.forEach((m, i) => {
        const k = ease.volta(fase(p, 0.05 + i * 0.06, 0.4 + i * 0.06));
        m.scale.set(1, 1, Math.max(0.001, k));
        m.position.y = (1 - k) * -0.6;
      });
      grupo.rotation.y = (1 - ease.suave(fase(p, 0, 0.85))) * -0.6;
      chave.position.x = 5 - 10 * ease.suave(p); // brilho percorre o dourado
      const c = ease.suave(fase(p, 0, 0.9));
      camera.position.set(0, 7 - 4.6 * c, 13 - 1.5 * c);
      camera.lookAt(0, 1.7, 0);
    },
  };
}

// Casa: as peças caem no lugar (base, paredes, telhado, porta e janelas douradas); câmera gira 35° devagar.
// montada: true → começa com as peças já no lugar (para voltar à mesma casa em outra cena).
export function casa(palco, { dur = 6, tema, montada = false } = {}) {
  const { cena, camera } = novaCena(palco, { tema });
  const M = materiais();
  const pecas = [];
  const add = (geo, mat, x, y, z) => { const m = sombra(new THREE.Mesh(geo, mat)); m.userData.alvo = new THREE.Vector3(x, y, z); cena.add(m); pecas.push(m); return m; };
  add(new THREE.BoxGeometry(5.2, 0.25, 4.2), M.grafite, 0, 0.125, 0);
  add(new THREE.BoxGeometry(4.6, 2.4, 0.2), M.marmoreClaro, 0, 1.45, 1.9);
  add(new THREE.BoxGeometry(4.6, 2.4, 0.2), M.marmoreClaro, 0, 1.45, -1.9);
  add(new THREE.BoxGeometry(0.2, 2.4, 3.6), M.marmoreClaro, -2.2, 1.45, 0);
  add(new THREE.BoxGeometry(0.2, 2.4, 3.6), M.marmoreClaro, 2.2, 1.45, 0);
  const tri = new THREE.Shape([new THREE.Vector2(-2.7, 0), new THREE.Vector2(2.7, 0), new THREE.Vector2(0, 1.6)]);
  const telhado = new THREE.ExtrudeGeometry(tri, { depth: 4.4, bevelEnabled: false });
  telhado.translate(0, 0, -2.2);
  add(telhado, M.grafite, 0, 2.65, 0);
  add(new THREE.BoxGeometry(0.9, 1.6, 0.08), M.ouro, 0, 1.05, 2.02);
  add(new THREE.BoxGeometry(0.9, 0.8, 0.08), M.ouroLiso, -1.4, 1.6, 2.02);
  add(new THREE.BoxGeometry(0.9, 0.8, 0.08), M.ouroLiso, 1.4, 1.6, 2.02);
  return {
    cena, camera, pecas,
    update(t) {
      const p = t / dur;
      pecas.forEach((m, i) => {
        const k = montada ? 1 : ease.volta(fase(p, i * 0.06, i * 0.06 + 0.22));
        m.position.copy(m.userData.alvo);
        m.position.y += (1 - k) * 6;
        m.visible = k > 0;
      });
      const a = THREE.MathUtils.degToRad(-20 + 35 * ease.suave(p));
      const r = 21 - 2 * ease.suave(p);
      camera.position.set(Math.sin(a) * r, 6, Math.cos(a) * r);
      camera.lookAt(0, 4, 0); // casa no terço de baixo, título em cima
    },
  };
}

// Gráfico de barras: séries lado a lado, barras crescem em sequência; câmera desliza pelo eixo.
// series: [{ nome, valores:[...], material:'ouro'|'marmoreClaro'|'laranja'|'grafite' }]
// rotulos: índices das barras que mostram o valor (padrão: primeira e última).
// entradas: segundo (local) em que cada barra começa a subir, para casar com a fala (padrão: em sequência).
export function grafico(palco, { dur = 6, series, formato = reais, rotulos, alturaMax = 6, tema, entradas } = {}) {
  const { cena, camera, T } = novaCena(palco, { tema });
  const M = materiais();
  const n = series[0].valores.length;
  const max = Math.max(...series.flatMap((s) => s.valores));
  const passo = 0.85, larg = 0.32;
  const x0 = -((n - 1) * passo) / 2;
  const idx = rotulos ?? [0, n - 1];
  const barras = [];
  series.forEach((s, si) => {
    const dx = (si - (series.length - 1) / 2) * (larg + 0.06);
    s.valores.forEach((v, i) => {
      const h = (v / max) * alturaMax;
      const geo = new THREE.BoxGeometry(larg, 1, larg);
      geo.translate(0, 0.5, 0);
      const b = sombra(new THREE.Mesh(geo, M[s.material ?? (si ? T.serie2 : 'ouro')]));
      b.position.set(x0 + i * passo + dx, 0, 0);
      cena.add(b);
      let r = null;
      if (idx.includes(i)) {
        r = rotulo(formato(v), { tam: 64, altura: 0.45, cor: si ? T.texto : CSS.ouro, fundo: T.pilula });
        const borda = i === 0 ? 0.45 : i === n - 1 ? -0.45 : 0; // puxa para dentro do quadro 9:16
        r.position.set(x0 + i * passo + borda, h + 0.45, si ? 0.6 : 0.3);
        cena.add(r);
      }
      barras.push({ b, h, i, si, r });
    });
  });
  return {
    cena, camera,
    update(t) {
      const p = t / dur;
      barras.forEach(({ b, h, i, si, r }) => {
        const a = entradas ? entradas[i] / dur + si * 0.04 : 0.05 + (i / n) * 0.45 + si * 0.04;
        const d = entradas ? 1.2 / dur : 0.2; // com entradas, cada barra sobe em 1,2 s
        const k = ease.saida(fase(p, a, a + d));
        b.scale.y = Math.max(0.001, h * k);
        if (r) r.material.opacity = fase(p, a + d * 0.75, a + d * 1.25);
      });
      const c = ease.suave(p);
      camera.position.set(0, alturaMax * 0.75, 23 - 1.5 * c); // aproximação lenta
      camera.lookAt(0, alturaMax * 0.62, 0);
    },
  };
}

// Linha do tempo: um fio dourado avança para o fundo; cada marco sobe quando o fio chega; câmera acompanha.
// progresso(t): opcional, devolve 0..1 do caminho (ex.: curva([...]) para parar num marco durante a fala).
export function linhaDoTempo(palco, { dur = 8, marcos, tema, progresso } = {}) {
  const { cena, camera, T } = novaCena(palco, { tema, tamPiso: 80 });
  const M = materiais();
  const passo = 4, total = (marcos.length - 1) * passo;
  const geo = new THREE.BoxGeometry(0.12, 0.06, 1);
  geo.translate(0, 0.03, -0.5);
  const fio = sombra(new THREE.Mesh(geo, M.ouroLiso));
  cena.add(fio);
  const itens = marcos.map((txt, i) => {
    const z = -i * passo;
    const pino = sombra(new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.35, 0.5, 48), M.ouro));
    pino.position.set(0, 0.25, z);
    const num = rotulo(String(i + 1), { tam: 72, cor: CSS.preto, altura: 0.32 });
    num.position.set(0, 0.62, z);
    const nome = rotulo(txt, { tam: 64, cor: T.texto, peso: 600, altura: 0.42 });
    nome.position.set(0, 1.3, z); // em cima do marco: no 9:16 não cabe texto dos lados
    cena.add(pino, num, nome);
    return { pino, num, nome, z };
  });
  return {
    cena, camera,
    update(t) {
      const p = progresso ? progresso(t) : ease.suave(fase(t / dur, 0.03, 0.92));
      const cab = p * total;
      fio.scale.z = Math.max(0.001, cab);
      itens.forEach(({ pino, num, nome, z }) => {
        const k = ease.volta(clamp01((cab + z + 0.6) / 1.2));
        pino.scale.set(1, Math.max(0.001, k), 1);
        num.material.opacity = k;
        nome.material.opacity = k * (1 - clamp01((cab + z - 3) / 1.5)); // some ao passar, para não cruzar a câmera
      });
      camera.position.set(1.2, 3.4, -cab + 7);
      camera.lookAt(0, 0.6, -cab - 2);
    },
  };
}

// Conta: barras soltas numa fileira, cada uma com a própria altura (valores de unidades diferentes:
// mensal x uma vez), valor em cima e nome na base. Uma barra pode se dividir em partes (ex.: amortização + juros).
// itens: [{ nome, texto, h, x, material, entra, partes:[{ texto, h, material }], divide }]
// Use com cam: trilha([...]) para a câmera deslizar de barra em barra.
export function conta(palco, { dur = 8, itens, tema } = {}) {
  const { cena, camera, T } = novaCena(palco, { tema });
  const M = materiais();
  const larg = 1.1;
  const caixa = (h, mat) => { const g = new THREE.BoxGeometry(larg, 1, larg); g.translate(0, 0.5, 0); const b = sombra(new THREE.Mesh(g, mat)); b.userData.h = h; return b; };
  const barras = itens.map((it) => {
    const mat = M[it.material ?? 'ouro'];
    const pecas = (it.partes ?? [{ h: it.h, material: it.material }]).map((pt) => { const b = caixa(pt.h, M[pt.material ?? 'ouro']); b.position.x = it.x; cena.add(b); return { b, pt }; });
    const topo = pecas.reduce((a, { pt }) => a + pt.h, 0);
    const valor = rotulo(it.texto, { tam: 56, altura: 0.36, cor: CSS.ouro, fundo: T.pilula });
    valor.position.set(it.x, topo + 0.55, 0.7);
    const nome = rotulo(it.nome, { tam: 48, altura: 0.28, cor: T.texto, peso: 600 });
    nome.position.set(it.x, 0.35, 1.3);
    cena.add(valor, nome);
    const rotPartes = (it.partes ?? []).map((pt, i, arr) => {
      if (!pt.texto) return null;
      const base = arr.slice(0, i).reduce((a, q) => a + q.h, 0);
      const r = rotulo(pt.texto, { tam: 48, altura: 0.28, cor: T.texto, peso: 700, fundo: T.pilula });
      r.position.set(it.x, base + pt.h / 2, 1.0);
      cena.add(r);
      return r;
    });
    return { it, pecas, valor, nome, rotPartes, mat };
  });
  return {
    cena, camera,
    update(t) {
      barras.forEach(({ it, pecas, valor, nome, rotPartes, mat }) => {
        const k = ease.saida(fase(t, it.entra ?? 0, (it.entra ?? 0) + 1.2));
        const dv = it.divide != null ? ease.suave(fase(t, it.divide, it.divide + 1)) : 0;
        let y = 0;
        pecas.forEach(({ b, pt }, i) => {
          b.material = it.divide != null && t < it.divide ? mat : M[pt.material ?? 'ouro']; // antes de dividir é uma barra só
          b.scale.y = Math.max(0.001, pt.h * k);
          b.position.y = y + i * 0.18 * dv; // as partes se afastam um pouco ao dividir
          y += pt.h * k;
          b.visible = k > 0;
        });
        valor.material.opacity = fase(t, (it.entra ?? 0) + 0.9, (it.entra ?? 0) + 1.4);
        valor.position.y = y + 0.55 + (pecas.length - 1) * 0.18 * dv;
        nome.material.opacity = k * (1 - dv); // ao dividir, os nomes das partes tomam o lugar
        rotPartes.forEach((r) => r && (r.material.opacity = dv));
      });
      camera.position.set(0, 4, 14);
      camera.lookAt(0, 2.5, 0);
    },
  };
}

export const CENAS = { vinheta, casa, grafico, linhaDoTempo, conta };

// curva([[t, valor], ...]): valor (número ou lista) entre chaves com ease suave; para em cada chave.
export function curva(chaves) {
  return (t) => {
    if (t <= chaves[0][0]) return chaves[0][1];
    for (let i = 1; i < chaves.length; i++) {
      const [t1, v1] = chaves[i];
      if (t > t1) continue;
      const [t0, v0] = chaves[i - 1];
      const k = ease.suave(fase(t, t0, t1));
      return Array.isArray(v0) ? v0.map((x, j) => x + (v1[j] - x) * k) : v0 + (v1 - v0) * k;
    }
    return chaves[chaves.length - 1][1];
  };
}

// trilha([[t, [x,y,z] posição, [x,y,z] alvo], ...]): câmera própria para uma cena do plano (opção cam).
// Serve para ligar cenas: termine uma no enquadramento em que a próxima começa.
export function trilha(chaves) {
  const pos = curva(chaves.map(([t, p]) => [t, p]));
  const alvo = curva(chaves.map(([t, , a]) => [t, a]));
  return (t, camera) => { camera.position.set(...pos(t)); camera.lookAt(...alvo(t)); };
}

// =====================================================================
// Montagem: plano = [{ cena:'casa', inicio:0, dur:6, ...opções }]
// Registra o buildReady e o hf-seek do HyperFrames.
// =====================================================================
export function iniciar(canvas, plano) {
  window.__hf = window.__hf || {};
  window.__hf.buildReady = window.__hf.buildReady || {};
  let montadas = null;
  const renderAt = (t) => {
    if (!montadas) return;
    const item = montadas.find((m) => t >= m.inicio && t < m.inicio + m.dur) ?? montadas[montadas.length - 1];
    const local = Math.min(t - item.inicio, item.dur);
    item.update(local);
    if (item.cam) item.cam(local, item.camera); // câmera do plano substitui a da cena
    palco.renderer.render(item.cena, item.camera);
  };
  const palco = criarPalco(canvas);
  const pronto = (async () => {
    await Promise.all([document.fonts.load('700 64px Montserrat'), document.fonts.load('600 64px Montserrat')]);
    montadas = plano.map((p) => ({ ...p, ...CENAS[p.cena](palco, p) }));
    for (const m of montadas) { m.update(0); await palco.renderer.compileAsync(m.cena, m.camera); }
    renderAt(0);
  })();
  window.__hf.buildReady.pinciara3d = pronto;
  window.addEventListener('hf-seek', (e) => renderAt(e.detail.time));
  return { renderAt, pronto, palco };
}
