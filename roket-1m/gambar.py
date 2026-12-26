"""Membuat rancangan.svg (ukuran diambil dari hitung.py)."""
from hitung import *
m, x = cg(PARTS + [MOTOR]); c = cp()
o = []; S = 1.38; X0 = 90; Y = 270
X = lambda v: X0 + v * S
def line(a, b, p, q, w=1.5, col="#1d2a3a", ex=""): o.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{p:.1f}" y2="{q:.1f}" stroke="{col}" stroke-width="{w}" {ex}/>')
def rect(a, b, w, h, f="none", ex=""): o.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="#1d2a3a" stroke-width="1.5" {ex}/>')
def text(a, b, s, z=16, an="middle", ex=""): o.append(f'<text x="{a:.1f}" y="{b:.1f}" font-size="{z}" text-anchor="{an}" {ex}>{s}</text>')
def poly(pts, f): o.append('<polygon points="%s" fill="%s" stroke="#1d2a3a" stroke-width="1.5"/>' % (" ".join(f"{a:.1f},{b:.1f}" for a, b in pts), f))
A = 'marker-start="url(#a)" marker-end="url(#a)"'
def dimh(a, b, y, s, y0=None):
    if y0 is not None:
        for v in (a, b): line(v, y0, v, y + (5 if y > y0 else -5), .8, "#68788a")
    line(a, y, b, y, 1, "#68788a", A); text((a + b) / 2, y - 6, s, 15)
def dimv(xx, a, b, s, x0=None):
    if x0 is not None:
        for v in (a, b): line(x0, v, xx + (5 if xx > x0 else -5), v, .8, "#68788a")
    line(xx, a, xx, b, 1, "#68788a", A); text(xx + 8, (a + b) / 2 + 5, s, 15, "start")
def head(a, b, s): text(a, b, s, 20, "start", 'font-weight="700"')
def balloon(n, px, py, bx, by):
    line(px, py, bx, by, 1); o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="14" fill="#fff" stroke="#1d2a3a" stroke-width="1.5"/>'); text(bx, by + 5, n, 15)

R = D / 2 * S
text(60, 58, "RANCANGAN ROKET MODEL 1 METER", 30, "start", 'font-weight="700"')
text(60, 86, "Motor pabrikan D12, diameter 24 mm. Semua ukuran dalam mm.", 17, "start")
head(60, 130, "Tampak samping (potongan)")
# hidung ogive
rho = ((D/2)**2 + NOSE**2) / D
top = [(v, math.sqrt(rho**2 - (NOSE - v)**2) + D/2 - rho) for v in range(0, NOSE + 1, 5)]
poly([(X(v), Y - r*S) for v, r in top] + [(X(v), Y + r*S) for v, r in reversed(top)], "#f0b9a0")
rect(X(NOSE), Y - R, (L - NOSE) * S, 2 * R, "#eef3f7")
rect(X(NOSE), Y - R + 4, 45 * S, 2 * R - 8, "#f0b9a0", 'stroke-dasharray="5 4"')
# pita tergulung di rongga hidung
rect(X(114), Y - 28, 75 * S, 19, "#f2904c", 'rx="4"')
# parasut, sumbat pelindung, tali
rect(X(205), Y - 24, 80 * S, 48, "#f6d878", 'rx="16"')
rect(X(290), Y - 30, 85 * S, 60, "#d8dee5", 'rx="8"')
o.append(f'<path d="M{X(222)} {Y+R-3} L{X(214)} {Y+16}" fill="none" stroke="#b0402a" stroke-width="2"/>')
# dudukan motor
def mount(px, y, s):
    r = D/2*s; h = 12.75*s
    rect(px(900), y - h, 95*s, 2*h, "#d9c4a0")
    for v in (915, 975): 
        rect(px(v), y - r + 1, 5*s, r - h, "#9c7a4a"); rect(px(v), y + h, 5*s, r - h - 1, "#9c7a4a")
    rect(px(926), y - h + 1, 5*s, 4*s, "#9c7a4a"); rect(px(926), y + h - 4*s - 1, 5*s, 4*s, "#9c7a4a")
    rect(px(931), y - 12*s + 1, 70*s, 24*s - 2, "#c9584a")
mount(X, Y, S)
xf = L - ROOT
def fin(px, y, s, d): return [(px, y), (px + SWEEP*s, y + d*SPAN*s), (px + (SWEEP+TIP)*s, y + d*SPAN*s), (px + ROOT*s, y)]
poly(fin(X(xf), Y - R, S, -1), "#8fb4d0"); 
rect(X(205), Y + R - 5, 40*S, 4, "#b0402a")
for v in (710, 900): rect(X(v), Y + R, 40*S, 8, "#fff")
line(X(-15), Y, X(1025), Y, .8, "#68788a", 'stroke-dasharray="18 5 4 5"')
# CG & CP
for v, n, col in ((x, "CG", "#1a6b3c"), (c, "CP", "#a02818")):
    line(X(v), Y - R - 30, X(v), Y + R + 12, 2, col); text(X(v), Y - R - 38, f"{n} {v:.0f}", 16, ex=f'fill="{col}" font-weight="700"')
for n, px, py, bx in ((1, 90, Y-14, 90), (2, 440, Y-R+2, 440), (3, 240, Y-14, 215), (4, 332, Y-20, 332)): balloon(n, X(px), py, X(bx), Y - R - 48)
balloon(5, X(xf + 45), Y - R - 30, X(890), Y - R - 78)
balloon(6, X(738), Y + R + 5, X(775), Y + R + 34)
yb = Y + R
dimh(X(0), X(NOSE), yb + 62, NOSE, yb + 14); dimh(X(NOSE), X(L), yb + 62, L - NOSE, yb + 14)
dimh(X(0), X(L), yb + 98, "1000", yb + 60)
dimv(X(1030), Y - R, Y + R, f"Ø{D}", X(1002))
# detail sirip
y0 = 475; s = 3
head(60, y0, f"Pola sirip (buat {N})")
poly(fin(90, y0 + 70, s, 1), "#8fb4d0"); fx = 90
dimh(fx, fx + ROOT*s, y0 + 48, f"{ROOT} (sisi menempel di badan)", y0 + 68)
yb = y0 + 70 + SPAN*s
dimh(fx + SWEEP*s, fx + (SWEEP+TIP)*s, yb + 32, TIP, yb + 2); dimh(fx, fx + SWEEP*s, yb + 32, SWEEP, yb + 2)
dimv(fx + ROOT*s + 22, y0 + 70, yb, SPAN, fx + ROOT*s + 2)
text(60, yb + 68, "Balsa 3 mm, serat mengikuti sisi depan", 15, "start")
# tampak belakang
cx, cy, s = 620, y0 + 150, 1.75
head(500, y0, "Tampak belakang")
for k in range(N):
    o.append(f'<rect x="{cx-1.5*s}" y="{cy-(D/2+SPAN)*s}" width="{3*s}" height="{SPAN*s}" fill="#8fb4d0" stroke="#1d2a3a" stroke-width="1.5" transform="rotate({k*360/N} {cx} {cy})"/>')
for r, f in ((25, "#9c7a4a"), (12.75, "#d9c4a0"), (12, "#c9584a"), (3, "#1d2a3a")): o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*s}" fill="{f}" stroke="#1d2a3a" stroke-width="1.5"/>')
o.append(f'<circle cx="{cx+28*s*math.sin(math.pi/3):.1f}" cy="{cy-28*s*math.cos(math.pi/3):.1f}" r="{3*s}" fill="#fff" stroke="#1d2a3a" stroke-width="1.5"/>')
text(cx, yb + 68, f"{N} sirip, jarak {360//N}°", 15)
# dudukan motor diperbesar
s = 4.2; mx = 830; my = y0 + 168; M = lambda v: mx + (v - 890) * s
head(800, y0, "Detail dudukan motor (potongan)")
rect(M(890), my - 25*s, 110*s, 50*s, "#eef3f7"); mount(M, my, s)
text(M(966), my + 6, "7  Motor D12 (24 × 70)", 17, ex='fill="#fff"')
for n, px, py, bx in ((8, 905, my - 12.75*s + 1, 905), (9, 928.5, my - 10.5*s, 935), (10, 977.5, my - 18*s, 977.5)): balloon(n, M(px), py, M(bx), my - 25*s - 22)
by = my + 25*s
dimh(M(900), M(995), by + 26, "95", by + 2)
dimh(M(931), M(1001), by + 54, "70", by + 2)
text(800, by + 82, "Lubang cincin Ø25,5, luar Ø48. Kait menahan motor dari belakang.", 15, "start")
# tabel
ty = 860
head(60, ty, "Daftar bagian")
rows = ["1  Hidung ogive + pita krep 75 × 750", "2  Tabung karton Ø luar 50, dalam 48", "3  Parasut Ø450, tali Kevlar ke badan", "4  Kapas tahan api, tebal 85", "5  Sirip balsa 3 mm", "6  Pemandu Ø dalam 6, panjang 40 (2 buah)", "7  Motor pabrikan D12-3 atau D12-5", "8  Tabung motor Ø dalam 24,5", "9  Cincin penahan dorong, lubang Ø16", "10  Cincin penengah tripleks 5 mm (2 buah)"]
for i, r in enumerate(rows): text(60 + 370 * (i // 5), ty + 32 + 27 * (i % 5), r, 16, "start")
head(850, ty, "Hasil hitungan")
h = fly(m, .75)
for i, r in enumerate([f"Berat siap terbang ±{m} g", f"Jarak CG ke CP {(c-x)/D:.1f}".replace(".", ",") + " × diameter (stabil)", f"Ketinggian ±{round(h[0], -1):.0f} m, tanpa angin", f"Kecepatan maksimum ±{h[1]:.0f} m/s", "Batang peluncur Ø5, panjang minimal 1200"]): text(850, ty + 32 + 27*i, r, 16, "start")
head(1240, ty, "Wajib dicek")
for i, r in enumerate(["Timbang dan ukur CG asli", "CG maksimal 610 dari hidung", "Jarak orang minimal 10 m", "Angin maksimal 3 m/s", "Hanya motor pabrikan utuh"]): text(1240, ty + 32 + 27*i, r, 16, "start")
open("rancangan.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1040" width="1600" height="1040" font-family="DejaVu Sans, Arial, sans-serif" fill="#1d2a3a"><defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#68788a"/></marker></defs><rect width="1600" height="1040" fill="#fff"/><rect x="20" y="20" width="1560" height="1000" fill="none" stroke="#1d2a3a" stroke-width="2"/>' + "".join(o) + "</svg>")
