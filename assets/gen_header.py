from PIL import ImageFont
import os, sys
# 다시 만들기: python assets/gen_header.py assets
D = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else D
B = ImageFont.truetype("C:/Windows/Fonts/malgunbd.ttf", 100)  # 폭 어림용(굵게, 넉넉하게)
def w(s, size): return B.getlength(s) * size / 100

NAME = "Susan"
ROLE = "AI Engineer, Backend Developer"
TAG = ["필요한 것부터 직접 만들어 쓰고", "운영하며 부딪힌 문제를 고쳐 왔습니다."]
SERVICES = [
    ("다온뱅크", "daon.chozip.com"),
    ("stock-bot", "stock.chozip.com"),
    ("Interface Hub", "interface-hub.chozip.com"),
    ("Latent", "latent.chozip.com"),
    ("budgetBook", "budget.chozip.com"),
    ("고양이 수유 리포트", "cat.chozip.com"),
    ("빌라 경매 모의입찰", "auction.chozip.com"),
    ("에이전트 레시피", "prompt.chozip.com"),
    ("냉장고 재료 레시피 도우미", "easycook.chozip.com"),
]
TH = {
    "light": dict(bg="#ffffff", line="#d0d7de", panel="#f6f8fa", text="#1f2328", sub="#59636e", div="#eaeef2", on="#1a7f37", halo="#dafbe1"),
    "dark":  dict(bg="#0d1117", line="#30363d", panel="#161b22", text="#e6edf3", sub="#9198a1", div="#21262d", on="#3fb950", halo="#12361f"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',Helvetica,Arial,sans-serif"

def roster(c, x, y, pw, rowh=22):
    o = [f'<text x="{x+16}" y="{y+26}" font-size="13" font-weight="600" fill="{c["sub"]}">지금 운영 중인 서비스</text>']
    yy = y + 40
    for i, (n, dom) in enumerate(SERVICES):
        cy = yy + rowh / 2
        o.append(f'<circle cx="{x+20}" cy="{cy}" r="5.5" fill="{c["halo"]}"/><circle cx="{x+20}" cy="{cy}" r="3" fill="{c["on"]}"/>')
        o.append(f'<text x="{x+33}" y="{cy+4.5}" font-size="13" font-weight="600" fill="{c["text"]}">{n}</text>')
        o.append(f'<text x="{x+pw-16}" y="{cy+4.5}" font-size="12.5" text-anchor="end" fill="{c["sub"]}">{dom}</text>')
        yy += rowh
    return o, yy + 12 - y

def build(t, mode):
    c = TH[t]; o = []
    if mode == "wide":
        W, X = 846, 34
        o.append(f'<text x="{X}" y="86" font-size="52" font-weight="700" letter-spacing="-1.5" fill="{c["text"]}">{NAME}</text>')
        o.append(f'<text x="{X+2}" y="118" font-size="17" font-weight="500" fill="{c["sub"]}">{ROLE}</text>')
        o.append(f'<line x1="{X+2}" x2="{X+42}" y1="146.5" y2="146.5" stroke="{c["on"]}" stroke-width="3" stroke-linecap="round"/>')
        for i, s in enumerate(TAG):
            o.append(f'<text x="{X+2}" y="{180+i*25}" font-size="16" fill="{c["text"]}">{s}</text>')
        px, pw = 470, 846 - 470 - 18
        r, ph = roster(c, px, 18, pw)
        o.insert(0, f'<rect x="{px}" y="18" width="{pw}" height="{ph}" rx="10" fill="{c["panel"]}" stroke="{c["div"]}"/>')
        o += r
        H = 18 + ph + 18
    else:
        W, X = 372, 18
        o.append(f'<text x="{X}" y="62" font-size="42" font-weight="700" letter-spacing="-1.2" fill="{c["text"]}">{NAME}</text>')
        o.append(f'<text x="{X+1}" y="90" font-size="15" font-weight="500" fill="{c["sub"]}">{ROLE}</text>')
        o.append(f'<line x1="{X+1}" x2="{X+37}" y1="112.5" y2="112.5" stroke="{c["on"]}" stroke-width="3" stroke-linecap="round"/>')
        for i, s in enumerate(TAG):
            o.append(f'<text x="{X+1}" y="{142+i*23}" font-size="15" fill="{c["text"]}">{s}</text>')
        px, py, pw = 12, 182, W - 24
        r, ph = roster(c, px, py, pw)
        o.insert(0, f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{c["panel"]}" stroke="{c["div"]}"/>')
        o += r
        H = py + ph + 12
    # 넘침 검사
    for n, dom in SERVICES:
        assert 33 + w(n, 13) + 14 + w(dom, 12.5) < pw - 16, (mode, n)
    assert X + w(TAG[1], 16 if mode == "wide" else 15) < (px - 20 if mode == "wide" else W - 12), (mode, "tag")
    alt = f"{NAME}, {ROLE}. {' '.join(TAG)} 지금 운영 중인 서비스: " + ", ".join(f"{n}({d})" for n, d in SERVICES)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img" aria-label="{alt}">'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>' + "".join(o) + "</svg>")

ICON = {
    "web": lambda c: f'<circle cx="0" cy="0" r="7" fill="none" stroke="{c}" stroke-width="1.6"/><ellipse cx="0" cy="0" rx="3" ry="7" fill="none" stroke="{c}" stroke-width="1.4"/><line x1="-7" x2="7" y1="0" y2="0" stroke="{c}" stroke-width="1.4"/>',
    "mail": lambda c: f'<rect x="-7.5" y="-5.5" width="15" height="11" rx="2" fill="none" stroke="{c}" stroke-width="1.6"/><polyline points="-7,-4.5 0,1 7,-4.5" fill="none" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>',
}
def button(t, icon, label):
    c = TH[t]; H = 36; W = round(16 + 16 + 8 + w(label, 14) * 0.93 + 18)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img" aria-label="{label}">'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="{H/2}" fill="{c["panel"]}" stroke="{c["line"]}"/>'
            f'<g transform="translate(24 18)">{ICON[icon](c["text"])}</g>'
            f'<text x="40" y="22.5" font-size="14" font-weight="600" fill="{c["text"]}">{label}</text></svg>')

for t in TH:
    open(os.path.join(OUT, f"header-{t}.svg"), "w", encoding="utf-8").write(build(t, "wide"))
    open(os.path.join(OUT, f"header-mobile-{t}.svg"), "w", encoding="utf-8").write(build(t, "narrow"))
    open(os.path.join(OUT, f"btn-portfolio-{t}.svg"), "w", encoding="utf-8").write(button(t, "web", "포트폴리오 사이트"))
    open(os.path.join(OUT, f"btn-email-{t}.svg"), "w", encoding="utf-8").write(button(t, "mail", "fasosan@gmail.com"))
print("ok")
