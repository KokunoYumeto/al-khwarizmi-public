"""figures.py : the figures of Suter's commentary (1914) drawn again after the print, as TikZ macros \\SuFig{page} -> figures.tex. Coordinates: tenths of the width of the cut-out of the scan, y downwards; circles, chords and feet of perpendiculars are computed, free arcs follow the print."""
from math import cos, sin, pi, sqrt, atan2, degrees, radians
from pathlib import Path
F = {}
n2 = lambda x: ("%.3f" % x).rstrip("0").rstrip(".").replace("-0.", "-.") if abs(x) >= .0005 else "0"
pt = lambda p: "(%s,%s)" % (n2(p[0]), n2(p[1]))
add = lambda p, q, k=1: (p[0] + k * q[0], p[1] + k * q[1]); sub = lambda p, q: (p[0] - q[0], p[1] - q[1]); dot = lambda p, q: p[0] * q[0] + p[1] * q[1]
unit = lambda v: (v[0] / sqrt(dot(v, v)), v[1] / sqrt(dot(v, v))); ang = lambda p, q: degrees(atan2(q[1] - p[1], q[0] - p[0]))
foot = lambda p, a, b: add(a, unit(sub(b, a)), dot(sub(p, a), unit(sub(b, a))))
on = lambda c, r, d: (c[0] + r * cos(radians(d)), c[1] + r * sin(radians(d)))
def ray(a, b, c, r):
    "where the ray from a through b leaves the circle about c"
    d = unit(sub(b, a)); f = sub(a, c); h = dot(d, f); return add(a, d, -h + sqrt(h * h - dot(f, f) + r * r))
def bow(p, q, s):
    "the arc from p to q with the height s of its middle (s > 0: to the left-hand side below, seen from p to q)"
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); h = sqrt(dot(sub(q, p), sub(q, p))) / 2; u = unit(sub(q, p)); v = (-u[1], u[0]); R = (h * h + s * s) / (2 * s); c = add(m, v, s - R); a, b = ang(c, p), ang(c, q)
    if s > 0:
        while b > a: b -= 360
    return lambda t: on(c, R, a + (b - a) * t)
def meet(f, g):
    b = min(((f(i / 200), g(j / 200), i / 200, j / 200) for i in range(201) for j in range(201)), key=lambda x: dot(sub(x[0], x[1]), sub(x[0], x[1]))); t, u, w = b[2], b[3], .005
    for _ in range(30):
        c = min(((t + i * w / 4, u + j * w / 4) for i in range(-4, 5) for j in range(-4, 5)), key=lambda x: dot(sub(f(x[0]), g(x[1])), sub(f(x[0]), g(x[1])))); t, u = c; w *= .6
    return f(t)
class Fig:
    def __init__(s, scale): s.o = []; s.k = scale
    def line(s, *p, o=""): s.o.append(r"\draw%s %s;" % ("[%s]" % o if o else "", "--".join(map(pt, p))))
    def dash(s, *p): s.line(*p, o="Da")
    def circ(s, c, r): s.o.append(r"\draw %s circle[radius=%s];" % (pt(c), n2(r)))
    def curve(s, *p, o=""):
        if 3 <= len(p) <= 6:                           # a free arc: one polynomial through the points measured in the print
            T = [0]; [T.append(T[-1] + sqrt(dot(sub(a, b), sub(a, b)))) for a, b in zip(p[1:], p)]
            def L(t): w = [1.0] * len(p); [w.__setitem__(i, w[i] * (t - T[j]) / (T[i] - T[j])) for i in range(len(p)) for j in range(len(p)) if i != j]; return (sum(a * q[0] for a, q in zip(w, p)), sum(a * q[1] for a, q in zip(w, p)))
            p = [L(T[-1] * i / 24) for i in range(25)]
        s.o.append(r"\draw%s plot[smooth] coordinates {%s};" % ("[%s]" % o if o else "", "".join(map(pt, p))))
    def fn(s, f, a=0, b=1, n=28, o=""): s.curve(*[f(a + (b - a) * i / n) for i in range(n + 1)], o=o)
    def arc(s, c, r, a, b): s.fn(lambda t: on(c, r, a + (b - a) * t), n=12)
    def t(s, p, x, o=""): s.o.append(r"\node%s at %s {%s};" % ("[%s]" % o if o else "", pt(p), x))
    def m(s, p, x, dx=0, dy=0, o=""): s.t((p[0] + dx, p[1] + dy), "$%s$" % x, o)
    def code(s): return r"\begin{tikzpicture}[x=%smm,y=-%smm,line width=.5pt,line cap=round,line join=round,Da/.style={dash pattern=on 2.2pt off 1.9pt,line width=.4pt},every node/.style={inner sep=1pt,font=\footnotesize}]" % (s.k, s.k) + "\n" + "\n".join(s.o) + "\n" + r"\end{tikzpicture}"
# p. 44: the eccentric and the ecliptic
f = Fig(7.6); M, E, r = (3.74, 3.115), (5.42, 3.115), 2.57; Fp = on(M, r, ang(M, (2.06, 1.18))); S = on(M, r, ang(M, (1.91, 4.9))); H = foot(E, S, M); G = on(M, r, ang(E, S)); A, P, Q = on(M, r, 180), on(M, r, 0), on(E, r, 0)
f.circ(M, r); f.circ(E, r); f.dash(A, Q); f.dash(M, G); f.line(Fp, M); f.line(S, H, E, S); f.arc(S, .62, ang(S, M), ang(S, E)); f.arc(M, 1.0, ang(M, S), ang(M, G)); d = (ang(S, M) + ang(S, E)) / 2; f.t(on(S, .95, d), r"$\alpha$"); d = (ang(M, S) + ang(M, G)) / 2; f.t(on(M, 1.28, d), r"$\alpha$")
for p, x, a, b in ((A, "A", -.22, 0), (P, "P", .16, .26), (Q, "P'", .27, 0), (Fp, "F", -.2, -.12), (S, "S", -.2, .12), (G, "G", -.22, .1), (H, "H", .05, -.26), (M, "M", .06, .3), (E, "E", .06, .28)): f.m(p, x, a, b)
F["44"] = f.code()
# p. 47: deferent, equant and epicycle
def planet(E, d, R, r, H, e):
    M, Q0 = add(E, (0, -d)), add(E, (0, -2 * d)); return M, Q0
f = Fig(8.6); E, d, R = (4.355, 6.05), .585, 3.825; M, E1 = add(E, (0, -d)), add(E, (0, -2 * d)); H = (2.31, 3.8); r = sqrt(dot(sub(H, M), sub(H, M))); A, B, G, K = add(E, (0, -R)), add(E, (0, R)), add(M, (0, -r)), add(M, (0, r)); Q, T = ray(E1, H, E, R), ray(E, H, E, R); S, N = foot(M, H, E1), foot(E, H, E1); Fp = on(E, R, ang(E, (7.355, 3.676)))
f.circ(E, R); f.circ(M, r); f.circ(H, .79); f.line(A, B); f.line(Q, N, E, T); f.line(H, M, S); f.line(on(E, R - .08, ang(E, Fp)), on(E, R + .08, ang(E, Fp)))
for p, x, a, b in ((A, "A", 0, -.24), (B, "B", 0, .25), (G, "G", .2, .22), (K, "K", .2, .2), (T, "R", -.06, -.22), (Q, "Q", -.2, -.1), (H, "H", .3, -.1), (E1, "E'", -.24, -.42), (S, "S", .13, -.24), (N, "N", .24, 0), (M, "M", -.2, .14), (E, "E", .2, .1), (Fp, "F", .16, -.18)): f.m(p, x, a, b)
F["47"] = f.code()
# p. 49: the anomaly on the epicycle
f = Fig(8.6); E, d, R = (4.46, 4.785), .645, 3.975; M, E1 = add(E, (0, -d)), add(E, (0, -2 * d)); H = (1.82, 3.435); r = sqrt(dot(sub(H, M), sub(H, M))); e = 1.015; P = on(H, e, 150.6); A, B, G, K = add(E, (0, -R)), add(E, (0, R)), add(M, (0, -r)), add(M, (0, r)); T1, Q, T = ray(E, H, E, R), ray(E1, H, E, R), ray(E, P, E, R); S = foot(P, H, T1); a0 = ang(E, (7.505, 2.23))
f.circ(E, R); f.circ(M, r); f.circ(H, e); f.line(A, B); f.line(E1, Q); f.line(T1, E, T); f.line(H, P, S); f.line(add(M, (-.07, 0)), add(M, (.07, 0))); f.line(on(E, R - .08, a0), on(E, R + .08, a0))
for p, x, a, b in ((A, "A", 0, -.24), (B, "B", 0, .25), (G, "G", .2, .22), (K, "K", .2, .2), (T1, "R", -.2, -.08), (Q, "Q", -.23, 0), (T, "T", -.2, .04), (P, "P", -.02, .27), (S, "S", .1, -.2), (H, "H", .24, -.2), (E1, "E'", .25, 0), (M, "M", .27, 0), (E, "E", .2, .06), (on(E, R, a0), "F", .16, -.18)): f.m(p, x, a, b)
F["49"] = f.code()
# p. 57: the stations
f = Fig(9.6); H, E, r = (0, 0), (6.04, 0), 1.66
def cut(a, b): return ray(a, b, H, r)
Kp = cut(E, (-.752, -1.48)); Gp = cut(E, (-.74, 1.489)); near = lambda q: (lambda u: add(E, u, 2 * dot(sub(H, E), u) - sqrt(dot(sub(q, E), sub(q, E)))))(unit(sub(q, E))); C, B = near(Kp), near(Gp); Fp = foot(H, B, Gp); w = degrees(atan2(sqrt(E[0] ** 2 - r * r), r)); D = on(H, r, w); A, P = (-r, 0), (r, 0)
f.circ(H, r); f.line(A, E, Kp); f.line(Gp, E, D); f.line(H, Fp); f.curve((-1.86, .3), (-1.83, .5), (-1.76, .7), o="->"); f.curve((1.76, -.24), (1.83, -.44), (1.85, -.64), o="->")
for p, x, a, b in ((A, "A", -.2, 0), (P, "P", .2, .2), (C, "C", -.16, .2), (Kp, "K", -.1, -.2), (Gp, "G", -.2, .12), (B, "B", -.12, -.2), (Fp, "F", -.02, .19), (D, "D", .04, .23), (H, "H", 0, -.2), (E, "E", .2, 0)): f.m(p, x, a, b)
F["57"] = f.code()
# p. 61: the latitude: the spherical triangle, and the two circles seen obliquely
f = Fig(8.4); A, B, C, B1, C1 = (8.05, 4.24), (2.11, 1.68), (2.06, 4.42), (4.52, 3.55), (4.56, 4.76)
f.curve(B, (3.2, 2.72), B1, (6.2, 4.08), A); f.curve(C, (3.3, 4.66), C1, (6.3, 4.64), A); f.curve(B, (1.93, 2.6), (1.91, 3.4), C); f.curve(B1, (4.48, 4.15), C1); f.curve((6.86, 4.17), (6.8, 4.36), (6.85, 4.56)); f.t((6.5, 4.36), r"$\alpha$")
for p, x, a, b in ((A, "A", .22, 0), (B, "B", 0, -.24), (C, "C", -.12, .24), (B1, "B'", .16, -.22), (C1, "C'", .04, .27)): f.m(p, x, a, b)
F["61a"] = f.code()
f = Fig(6); E = (7.4, 4.335); ec = lambda t: (E[0] + 2.13 * cos(radians(t)) + 4.727 * sin(radians(t)), E[1] - 3.175 * cos(radians(t)) + .357 * sin(radians(t))); de = lambda t: (E[0] + 2.13 * cos(radians(t)) + 5.529 * sin(radians(t)), E[1] - 3.175 * cos(radians(t)) - .918 * sin(radians(t)))
f.fn(ec, 81.4, 360, 60); f.fn(ec, 0, 81.4, 24, "Da"); f.fn(de, 0, 49.5, 20); f.fn(de, 49.5, 78, 10, "Da"); f.fn(de, 78, 281.4, 50); f.fn(de, 281.4, 360, 24, "Da"); H = de(65); P = (H[0] - .92 * cos(radians(42)), H[1] - .615 * sin(radians(42))); f.o.append(r"\draw %s ellipse[x radius=.92,y radius=.615];" % pt(H)); A, B, M = (P[0], 3.82), (H[0], E[1]), (8.6, E[1])
f.line(de(0), de(180)); f.line(E, B, H, M); f.line(E, P, A, E)
for p, x, a, b in ((P, "P", -.27, -.2), (H, "H", .32, 0), (A, "A", -.4, -.26), (B, "B", .33, .05), (M, "M", 0, .36), (E, "E", -.33, -.06)): f.m(p, x, a, b)
F["61b"] = f.code()
# p. 66: the crescent
f = Fig(8); c, R = (4.6, 6.989), 4.903; f.arc(c, R, -134, -46); C, M, S = on(c, R, -90), (4.6, 1.6), on(c, R, -64.95); f.line(C, M, S); f.t(on(c, R + .06, -123), r"\itshape\SuEcl", "rotate=33,above")
for p, x, a, b in ((M, "M", 0, -.24), (C, "C", 0, .25), (S, "S", .16, -.2)): f.m(p, x, a, b)
F["66"] = f.code()
# p. 70: the sines
f = Fig(12.6); q = 4 * cos(pi / 6); f.circ((0, 0), 4); f.line((0, -4), (0, 4)); f.line((-4, 0), (4, 0))
for s in (-1, 1): f.line((2 * s, -q), (2 * s, q)); f.line((-2, q * s), (2, q * s)); f.line((q * s, -2), (q * s, 2)); f.line((-q, 2 * s), (q, 2 * s)); f.line((s * 4 / 3, -.05), (s * 4 / 3, .05)); f.line((s * 8 / 3, -.05), (s * 8 / 3, .05))
for i, x in enumerate("I II III IV V VI VII VIII IX X XI XII".split()): f.t(on((0, 0), 4.22, -105 - 30 * i), r"\itshape " + x)
for i in range(6): f.t(((2 * i - 5) * 2 / 3, -.17), r"\scriptsize\itshape XX", "fill=white,inner sep=.4pt")
for x, l in ((-3.70, "VIII M. II S. XIX"), (-2.73, "XXI M. LVII S. XLI"), (-1, "XXX"), (1, "XXX"), (2.73, "XXI M. LVII S. XLI"), (3.70, "VIII M. II S. XIX")):
    f.t((x, .08), r"\begin{tabular}[t]{@{}c@{}}" + r"\\".join(["Gr."] + l.split()) + r"\end{tabular}", r"below,font=\fontsize{5.4}{5.9}\selectfont\itshape,inner sep=0pt")
f.t((-.17, -2.2), r"\itshape Sinus diminuti", "rotate=90"); f.t((0, 1.8), r"\itshape Sinus plani", "fill=white"); F["70"] = f.code()
# p. 72: the right-angled spherical triangle
f = Fig(8.4); A, B, C = (7.858, 2.6), (1.96, 4.534), (7.747, 4.66); f.curve(B, (3, 4.6), (4.4, 4.4), (5.75, 3.93), (6.9, 3.3), A); f.curve(B, (3.4, 4.99), (5.05, 5.2), (6.5, 5.04), C); f.curve(A, (7.94, 3.3), (7.9, 4), C)
for p, x in (((5.2, 3.9), "c"), ((5.3, 5.46), "a"), ((8.15, 3.65), "b"), ((7.95, 2.35), "A"), ((1.73, 4.53), "B"), ((7.95, 4.82), "C")): f.m(p, x)
F["72"] = f.code()
# p. 74, 91, 93: the meridian
def meridian(k, O, r, P, dashed):
    f = Fig(k); f.circ(O, r); [f.dash(O, on(O, r, P[x])) for x in dashed]; f.dash(on(O, r, 180), on(O, r, 0)); return f
O, r = (5.23, 5.355), 3.565; an = dict(Z=-90, P=-53.9, A=-143.9, E=-157.4, K=22.6, Q=36.1); f = meridian(9, O, r, an, "ZPAEKQ"); p = {k: on(O, r, v) for k, v in an.items()}; H, T = on(O, r, 180), on(O, r, 0); ho, eq, ek = bow(H, T, 1.245), bow(p["A"], p["Q"], 1.37), bow(p["E"], p["K"], .83); D, L, V = meet(ho, eq), meet(ho, ek), meet(eq, ek)
[f.fn(x) for x in (ho, eq, ek)]; N = min((eq(i / 400) for i in range(401)), key=lambda x: abs(x[0] - 5.66)); f.curve(p["P"], (7.38, 3.2), (7.2, 4.3), (6.8, 5.355), L, N); f.arc(D, .32, ang(D, eq(.62)), ang(D, ho(.55)))
for q, x, a, b in ((p["Z"], "Z", 0, -.22), (p["P"], "P", .12, -.2), (p["A"], "A", -.22, -.06), (p["E"], "E", -.22, 0), (p["K"], "K", .2, .04), (p["Q"], "Q", .18, .1), (H, "H", -.22, 0), (T, "T", .2, 0), (D, "D", -.2, .2), (N, "N", -.14, .2), (L, "L", .04, .27)): f.m(q, x, a, b)
f.t(add(V, (.1, -.18)), r"\SuAries"); F["74"] = f.code()
O, r = (4.908, 5.105), 3.767; an = dict(Z=-90, P=-48.3, E=-138.3, K=41.7, N=90, R=131.7); f = meridian(8.8, O, r, an, "ZPEKNR"); p = {k: on(O, r, v) for k, v in an.items()}; H, T = on(O, r, 180), on(O, r, 0); ho, ek = bow(H, T, 1.09), bow(p["E"], p["K"], 1.12); B = meet(ho, ek); near2 = lambda g, x: min((g(i / 400) for i in range(401)), key=lambda q: abs(q[0] - x)); M, A = near2(ek, 3.263), near2(ho, 3.158)
f.fn(ho); f.fn(ek); al = [p["Z"], (4.05, 2.816), (3.58, 3.87), M, A]; pm = [p["P"], (6.3, 2.68), (5.2, 3.24), (4.2, 3.97), M]; f.curve(*al); f.curve(*pm); f.arc(M, .42, ang(M, near2(ek, 2.95)), ang(M, (3.43, 4.35))); f.arc(M, .5, ang(M, (3.43, 4.35)), ang(M, (3.72, 4.5)))
for q, x, a, b in ((p["Z"], "Z", 0, -.22), (p["P"], "P", .16, -.12), (p["E"], "E", -.2, -.08), (p["K"], "K", .2, .06), (H, "H", -.22, 0), (T, "T", .2, 0), (M, "M", -.36, -.13), (A, "A", -.08, .24), (B, "B", -.06, .26), ((3.78, 2.84), "z", 0, 0), ((2.99, 5.5), "h", 0, 0)): f.m(q, x, a, b)
F["91"] = f.code()
O, r = (4.4, 5.8), 3.653; an = dict(Z=-90, P=-34.2, A=-124.2, E=-146.2, K=33.8, Q=55.8); f = meridian(9, O, r, an, "ZPAEKQ"); p = {k: on(O, r, v) for k, v in an.items()}; H, T = on(O, r, 180), on(O, r, 0); ho, eq, ek = bow(H, T, 1.226), bow(p["A"], p["Q"], 1.21), bow(p["E"], p["K"], .87); D, L, W = meet(ho, eq), meet(ho, ek), meet(eq, ek); M, N, R = near2(ek, 5.434), near2(eq, 4.118), near2(eq, 4.71); [f.fn(x) for x in (ho, eq, ek)]
f.curve(p["P"], (6.99, 4.8), (6.24, 5.82), (5.5, 6.5), L, N); f.curve(p["P"], (7.17, 4.8), (6.68, 5.84), (6.09, 6.68), M, R); f.arc(p["P"], .3, 235.8, 106)
for q, x, a, b in ((p["Z"], "Z", 0, -.22), (p["P"], "P", .2, -.06), (p["A"], "A", -.08, -.22), (p["E"], "E", -.22, -.06), (p["K"], "K", .2, .06), (p["Q"], "Q", .14, .18), (H, "H", -.22, 0), (T, "T", .2, 0), (W, "W", .22, -.2), (L, "L", 0, -.26), (D, "D", -.22, .14), (N, "N", -.24, .12), (R, "R", -.2, .14), (M, "M", .34, -.1), (p["P"], "s", -.45, 0)): f.m(q, x, a, b)
F["93"] = f.code()
# p. 83, 87, 88: conjunction and lunar eclipse
f = Fig(9); f.line((1.55, 0), (8.39, 0)); [f.line((x, -.12), (x, .12)) for x in (1.55, 6.63, 8.39)]; [f.m((x, -.34), l) for x, l in ((1.55, "M"), (6.63, "S"), (8.39, "K"))]; F["83"] = f.code()
def shadow(f, S, R, cap): f.arc(S, R, 180, 360); f.line(add(S, (-R, 0)), add(S, (R, 0))); f.m(add(S, (-R, 0)), "E", -.2, 0); f.m(add(S, (R, 0)), "K", .2, 0); f.m(S, "S", 0, .23); f.t(add(S, (0, .72)), cap)
f = Fig(9.2); R, r = 1.735, .472; S = (0, 0); shadow(f, S, R, "Fig. 1."); M = (0, -R); f.circ(M, r); f.line(S, (0, -R - r)); [f.m(q, x, a, b) for q, x, a, b in ((M, "M", .2, -.12), ((0, -R - r), "C", 0, -.18), ((0, -R + r), "A", -.16, .14))]
S = (5.1, 0); shadow(f, S, R, "Fig. 2."); M = (5.1, -.735); f.circ(M, r); f.line(S, (5.1, -R - r)); [f.m(q, x, a, b) for q, x, a, b in ((M, "M", .2, 0), ((5.1, -R - r), "C", 0, -.18), ((5.1, -R), "B", .14, -.16), ((5.1, -.735 + r), "A", -.15, .13))]; f.line((5.04, -.735), (5.16, -.735)); F["87"] = f.code()
f = Fig(9.2); R, r = 1.64, .47; S = (0, 0); shadow(f, S, R, "Fig. 3."); N = (0, -1.171); M = (sqrt((R + r) ** 2 - 1.171 ** 2), -1.171); f.circ(M, r); f.line(S, (0, -R)); f.line(N, M, S); f.m(N, "N", -.2, 0); f.m(M, "M", .22, 0)
S = (5.2, 0); shadow(f, S, R, "Fig. 4."); N = (5.2, -.644); M = (5.2 + sqrt((R - r) ** 2 - .644 ** 2), -.644); u = unit(sub(M, S)); f.circ(M, r); f.line(S, (5.2, -R)); f.line(N, M); f.line(S, add(S, u, R + r)); f.m(N, "N", -.2, 0); f.m(M, "M", .1, .18); f.m(add(S, u, R), "P", .2, .07); f.m(add(S, u, R + r), "T", .16, -.06); F["88"] = f.code()
# p. 99: the triangle of the rays
f = Fig(9); A, B, C = (7.316, 1.855), (2.17, 3.7), (7.38, 3.33); f.curve(B, (3.5, 3.52), (4.87, 3.145), (6.05, 2.59), A); f.curve(B, (3.2, 3.97), (4.34, 4.04), (5.8, 3.87), C); f.curve(A, (7.39, 2.6), C)
for q, x in (((5, 2.8), r"60^{\circ}"), ((7.6, 2.62), "b"), ((5, 4.2), "x"), ((7.45, 1.66), "A"), ((1.96, 3.7), "B"), ((7.6, 3.36), "C")): f.m(q, x)
F["99"] = f.code()
def write(path):
    path.write_bytes(("% The figures of Suter's commentary, drawn again after the print of 1914 (figures.py). \\SuFig{page}\n\\providecommand{\\SuEcl}{Ecliptic}\\providecommand{\\SuAries}{$\\Upsilon$}\n\\newcommand{\\SuFig}[1]{\\par\\addvspace{8pt plus 3pt}{\\centering\\leavevmode\\csname SuFig-#1\\endcsname\\par}\\addvspace{8pt plus 3pt}}\n" + "".join("\\expandafter\\newcommand\\csname SuFig-%s\\endcsname{%%\n%s}\n" % (k, v) for k, v in F.items())).encode())
if __name__ == "__main__": write(Path(__file__).with_name("figures.tex")); print(len(F), "figures")
