from PIL import ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 13)
ROWS = [
 ("AI · LLM", "#8B5CF6", ["LangChain","LangGraph","RAG","LLM APIs","pgvector","FAISS"]),
 ("ML", "#EC4899", ["FinBERT","XGBoost","scikit-learn"]),
 ("Backend", "#14B8A6", ["FastAPI","Node.js","Spring"]),
 ("Languages", "#6366F1", ["Python","TypeScript","Java","JavaScript"]),
 ("Data", "#3B82F6", ["PostgreSQL","Oracle","MySQL","Redis"]),
 ("Frontend", "#06B6D4", ["React","Next.js","Vue.js","Tailwind"]),
 ("Infra", "#64748B", ["Docker","Jenkins","Kafka","AWS","Azure","Linux"]),
]
TH = {
 "light": dict(bg="#ffffff", line="#d0d7de", chip="#f6f8fa", chipline="#d8dee4", text="#1f2328", label="#59636e", div="#eaeef2"),
 "dark":  dict(bg="#0d1117", line="#30363d", chip="#161b22", chipline="#30363d", text="#e6edf3", label="#9198a1", div="#21262d"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
def build(t, mode):
    if mode == "wide":
        W, PADX, LABW, CH, GAP, ROWGAP, FS, PAD = 846, 22, 108, 28, 7, 14, 13, 22
    else:
        W, PADX, LABW, CH, GAP, ROWGAP, FS, PAD = 372, 14, 0, 28, 6, 16, 13, 16
    c = TH[t]; out = []; y = 20
    for i, (lab, col, items) in enumerate(ROWS):
        if mode == "narrow":
            out.append(f'<circle cx="{PADX+5}" cy="{y+8}" r="4.5" fill="{col}"/>')
            out.append(f'<text x="{PADX+16}" y="{y+12.5}" font-size="13" font-weight="600" fill="{c["label"]}">{lab}</text>')
            y += 26
        x0 = PADX + LABW; x = x0; lines = [[]]
        for it in items:
            w = F.getlength(it) * 0.94 + PAD
            if x + w > W - PADX and lines[-1]:
                lines.append([]); x = x0
            lines[-1].append((it, x, w)); x += w + GAP
        h = len(lines) * CH + (len(lines) - 1) * GAP
        cy = y + CH / 2
        if mode == "wide":
            out.append(f'<circle cx="{PADX+5}" cy="{cy}" r="4.5" fill="{col}"/>')
            out.append(f'<text x="{PADX+18}" y="{cy+4.5}" font-size="13" font-weight="600" fill="{c["label"]}">{lab}</text>')
        for li, ln in enumerate(lines):
            yy = y + li * (CH + GAP)
            for it, xx, w in ln:
                out.append(f'<rect x="{xx:.1f}" y="{yy}" width="{w:.1f}" height="{CH}" rx="{CH/2}" fill="{c["chip"]}" stroke="{c["chipline"]}"/>')
                out.append(f'<text x="{xx+w/2:.1f}" y="{yy+CH/2+4.5}" font-size="13" font-weight="500" text-anchor="middle" fill="{c["text"]}">{it}</text>')
        y += h
        if i < len(ROWS) - 1:
            out.append(f'<line x1="{PADX}" x2="{W-PADX}" y1="{y+ROWGAP/2+0.5}" y2="{y+ROWGAP/2+0.5}" stroke="{c["div"]}"/>')
            y += ROWGAP
    H = y + 22
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img" aria-label="Tech Stack">'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>' + "".join(out) + "</svg>")
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else D  # 다시 만들기: python assets/gen_tech_stack.py assets
for t in TH:
    open(os.path.join(OUT, f"tech-stack-{t}.svg"), "w", encoding="utf-8").write(build(t, "wide"))
    open(os.path.join(OUT, f"tech-stack-mobile-{t}.svg"), "w", encoding="utf-8").write(build(t, "narrow"))
print("ok")
