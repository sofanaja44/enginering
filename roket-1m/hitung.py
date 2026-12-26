"""Perkiraan titik berat (CG), titik tekan (CP, Barrowman), dan ketinggian.
Satuan mm dan gram, posisi diukur dari ujung hidung."""
import math

D, L, NOSE = 50, 1000, 150
ROOT, TIP, SPAN, SWEEP, N = 80, 40, 45, 40, 3
XF = L - ROOT
# (nama, massa, posisi CG)
PARTS = [("Hidung", 25, 95), ("Tabung badan", 92, 575), ("Parasut", 20, 230),
         ("Tali kejut", 5, 225), ("Pita hidung", 3, 151), ("Kapas", 9, 332), ("Dudukan motor", 18, 950),
         ("Sirip", 5, 968), ("Lem, cat, pemandu", 12, 750)]
MOTOR = ("Motor D12", 43, 971)

def cg(parts):
    m = sum(p[1] for p in parts)
    return m, sum(p[1] * p[2] for p in parts) / m

def cp():
    cn_n, x_n = 2, 0.466 * NOSE  # hidung ogive
    r = D / 2
    lm = math.hypot(SWEEP + TIP / 2 - ROOT / 2, SPAN)
    cn_f = (1 + r / (SPAN + r)) * 4 * N * (SPAN / D) ** 2 / (
        1 + math.sqrt(1 + (2 * lm / (ROOT + TIP)) ** 2))
    x_f = XF + SWEEP / 3 * (ROOT + 2 * TIP) / (ROOT + TIP) + (
        ROOT + TIP - ROOT * TIP / (ROOT + TIP)) / 6
    return (cn_n * x_n + cn_f * x_f) / (cn_n + cn_f)

# Kurva dorong D12 pendekatan, diskalakan ke impuls total 16,8 Ns
CURVE = [(0, 0), (.1, 5), (.2, 14), (.28, 29), (.33, 20), (.42, 12),
         (.6, 10), (1.5, 9), (1.6, 0)]
IMP = sum((b[0]-a[0])*(a[1]+b[1])/2 for a, b in zip(CURVE, CURVE[1:]))

def thrust(t):
    for a, b in zip(CURVE, CURVE[1:]):
        if a[0] <= t < b[0]:
            return (a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])) * 16.8 / IMP
    return 0

def fly(m0, cd, rod=0.9, dt=1e-4):  # pemandu atas lepas dari batang 1,2 m setelah ±0,9 m
    y = v = t = vmax = vrod = 0
    area = math.pi * (D / 2000) ** 2
    while v >= 0:
        m = (m0 - 21 * min(t / 1.6, 1)) / 1000
        a = (thrust(t) - .6 * cd * area * v * abs(v)) / m - 9.81
        if y <= 0 and a < 0 and t < .5: a = 0
        v += a * dt; y += v * dt; t += dt; vmax = max(vmax, v)
        if not vrod and y >= rod: vrod = v
    return y, vmax, vrod, t - 1.6

if __name__ == "__main__":
    dry, x0 = cg(PARTS); m, x = cg(PARTS + [MOTOR]); c = cp()
    print(f"massa kosong {dry} g, siap terbang {m} g")
    print(f"CG kosong {x0:.0f}, CG siap terbang {x:.0f}, CP {c:.0f} mm, margin {(c-x)/D:.2f} D")
    for cd in (.6, .75, .9):
        print("Cd %.2f: tinggi %.0f m, vmaks %.0f m/s, lepas rel %.1f m/s, puncak %.1f s setelah motor habis" % (cd, *fly(m, cd)))
