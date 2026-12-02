import json
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "assets" / "narration_words.json").read_text(encoding="utf-8"))
WORDS = DATA["words"]

KEYWORDS = {
    "aluguel", "alugar", "compra", "comprar", "dinheiro", "caro", "conta",
    "parcela", "financiamento", "chaves", "entrada", "documentação", "itbi",
    "escritura", "registro", "quatro", "cinco", "cento", "imóvel", "rendendo",
    "juros", "altos", "investir", "sobra", "anos", "reserva", "liberdade",
    "caixa", "longo", "prazo", "estabilidade", "renda", "localizado", "emoção",
    "reformar", "reajustes", "patrimônio", "curto", "impulso", "lápis",
    "salva", "decisão", "direct", "real", "bairros", "bairro",
}

def highlight_word(w: str) -> str:
    clean = re.sub(r"[^\wÀ-ÿ]", "", w).lower()
    esc = html.escape(w)
    if clean in KEYWORDS or w.isupper() and len(clean) >= 4:
        return f'<span class="hi">{esc}</span>'
    return esc

# Group words into crisp 2-5 word chunks (target 3-4 words)
chunks = []
buf = []
for i, w in enumerate(WORDS):
    buf.append(w)
    text_so_far = " ".join(x["word"] for x in buf)
    next_w = WORDS[i + 1] if i + 1 < len(WORDS) else None

    flush = False
    if next_w is None:
        flush = True
    elif next_w["block"] != w["block"]:
        flush = True
    elif (next_w["start"] - w["end"]) > 0.26 and len(buf) >= 2:
        flush = True
    elif len(buf) >= 4:
        flush = True
    elif len(buf) >= 3 and len(text_so_far) >= 24:
        flush = True

    if flush:
        start = buf[0]["start"]
        # Extend slightly to natural handoff before next chunk, never overlapping
        raw_end = buf[-1]["end"] + 0.14
        if next_w is not None:
            raw_end = min(raw_end, next_w["start"] - 0.02)
        dur = max(0.32, round(raw_end - start, 3))
        chunks.append({
            "id": f"c{len(chunks)+1:03d}",
            "start": round(start, 3),
            "duration": dur,
            "html": " ".join(highlight_word(x["word"]) for x in buf),
        })
        buf = []

clips_html = "\n".join(
    f'    <div id="{c["id"]}" class="clip cap-slot" data-start="{c["start"]}" data-duration="{c["duration"]}" data-track-index="0" data-layout-allow-caption-zone data-layout-allow-safe-zone>\n'
    f'      <div id="{c["id"]}-in" class="cap-bar">{c["html"]}</div>\n'
    f'    </div>'
    for c in chunks
)

cues_js = ",\n".join(
    f'      ["#{c["id"]}-in", {c["start"]}, {c["duration"]}]'
    for c in chunks
)

template = f"""<template>
  <style>
    #root {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      font-family: "Inter", "Montserrat", sans-serif;
    }}

    /* Diversified Lower Architectural Caption Bar: bottom: 400px (y ≈ 1410px, above 380px platform safe zone) */
    .cap-slot {{
      position: absolute;
      left: 110px;
      bottom: 400px;
      width: 740px;
      display: flex;
      justify-content: center;
    }}

    .cap-bar {{
      position: relative;
      background: rgba(5, 5, 5, 0.78);
      border-left: 4px solid #ffbb00;
      border-top: 1px solid rgba(255, 187, 0, 0.24);
      border-bottom: 1px solid rgba(255, 187, 0, 0.24);
      border-right: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 4px;
      padding: 15px 26px;
      color: #ffffff;
      font-size: 35px;
      font-weight: 600;
      line-height: 1.22;
      letter-spacing: 0.01em;
      text-align: center;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.58);
    }}

    .hi {{
      color: #ffbb00;
      font-weight: 700;
    }}
  </style>

  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{clips_html}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    const cues = [
{cues_js}
    ];

    for (const [sel, start, dur] of cues) {{
      const inDur = Math.min(0.11, dur * 0.28);
      const outDur = Math.min(0.1, dur * 0.25);
      tl.fromTo(sel, {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: inDur, ease: "power3.out" }}, start);
      tl.fromTo(
        sel,
        {{ opacity: 1, y: 0 }},
        {{ opacity: 0, y: -5, duration: outDur, ease: "power2.in", immediateRender: false }},
        Math.max(start + inDur, start + dur - outDur)
      );
    }}

    window.__timelines = window.__timelines || {{}};
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

out_path = ROOT / "compositions" / "captions.html"
out_path.write_text(template, encoding="utf-8")
print(f"Generated {len(chunks)} short-chunk caption cues -> {out_path}")
