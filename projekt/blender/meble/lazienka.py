from siatka import Mebel
from geom import H

XW, XE, YS, YN = 0.161, 1.909, 0.0, 3.088
YP = 2.188
TP = 'Plytka_cegielka_biala'


SX0 = XE - 0.605


def _urzadzenie(nazwa, z0):
    m = Mebel(nazwa, 'lazienka')
    b = m.czesc('AGD_biale'); c = m.czesc('Czarny_mat'); s = m.czesc('Stal_nierdzewna'); e = m.czesc('Ekran')
    x0, x1 = SX0, SX0 + 0.60
    b.box(x0, x1, 0.005, 0.60, z0, z0 + 0.85)
    c.box(x0 + 0.03, x1 - 0.03, 0.60, 0.603, z0 + 0.74, z0 + 0.82)
    s.cyl(x0 + 0.30, z0 + 0.40, 0.19, 0.60, 0.603, n=48, axis='y')
    e.cyl(x0 + 0.30, z0 + 0.40, 0.155, 0.603, 0.605, n=48, axis='y')
    return m


def _lacznik():
    m = Mebel('Lazienka_Zestaw_laczacy', 'lazienka', kolizja=False)
    m.czesc('AGD_biale').box(SX0, SX0 + 0.60, 0.005, 0.60, 0.85, 0.87)
    return m


def _szafka_niska():
    m = Mebel('Lazienka_Szafka_niska', 'lazienka')
    o = m.czesc('Orzech'); r = m.czesc('Mosiadz'); c = m.czesc('Czarny_mat')
    x0, x1, y0, y1 = XW + 0.10, 1.20, 0.0, 0.32
    c.box(x0 + 0.03, x1 - 0.03, y0, y1 - 0.04, 0.0, 0.08)
    o.box(x0, x1, y0, y1 - 0.02, 0.08, 0.50)
    xs = (x0 + x1) / 2
    for a, b in ((x0, xs), (xs, x1)):
        o.box(a + 0.003, b - 0.003, y1 - 0.02, y1, 0.083, 0.497)
        r.cyl((a + b) / 2, y1 + 0.012, 0.012, 0.44, 0.452, n=16)
        r.box((a + b) / 2 - 0.004, (a + b) / 2 + 0.004, y1, y1 + 0.012, 0.442, 0.45)
    o.box(x0, x1, y0, y1, 0.50, 0.52)
    return m


def _polki():
    m = Mebel('Lazienka_Polki', 'lazienka', na_scianie=True, kolizja=False)
    o = m.czesc('Orzech'); k = m.czesc('Ceramika_kremowa'); z = m.czesc('Zielen_liscie')
    y0, y1 = 1.935, YP - 0.02
    for zz in (1.00, 1.30, 1.60):
        o.box(XW, XW + 0.20, y0, y1, zz, zz + 0.03)
    k.cyl(XW + 0.09, (y0 + y1) / 2, 0.045, 1.03, 1.17, n=24)
    k.cyl(XW + 0.08, (y0 + y1) / 2 - 0.04, 0.035, 1.33, 1.41, n=24)
    z.box(XW + 0.04, XW + 0.16, y0 + 0.05, y1 - 0.05, 1.63, 1.80)
    return m


def _wc():
    s = Mebel('Lazienka_Stelaz_WC', 'lazienka', na_scianie=True)
    s.czesc('Trawertyn').box(XW, 0.341, 0.66, 1.28, 0.0, 1.20)
    s.czesc('Mosiadz').box(0.341, 0.347, 0.89, 1.11, 0.95, 1.10)
    w = Mebel('Lazienka_WC', 'lazienka')
    c = w.czesc('Ceramika_biala')
    c.box(0.348, 0.40, 0.84, 1.16, 0.22, 0.42)
    c.cyl(0.64, 1.00, 0.24, 0.30, 0.40, n=32, ry=0.18)
    c.cyl(0.64, 1.00, 0.25, 0.40, 0.42, n=32, ry=0.18)
    return [s, w]


def _umywalka():
    m = Mebel('Lazienka_Umywalka', 'lazienka')
    o = m.czesc('Orzech'); c = m.czesc('Ceramika_biala'); r = m.czesc('Mosiadz')
    o.box(XW, 0.611, 1.30, 1.90, 0.42, 0.83)
    o.box(0.611, 0.618, 1.305, 1.895, 0.44, 0.81)
    r.box(0.618, 0.63, 1.55, 1.65, 0.75, 0.762)
    c.box(XW, 0.62, 1.29, 1.91, 0.83, 0.88)
    r.cyl(0.24, 1.60, 0.018, 0.88, 1.10)
    r.box(0.23, 0.38, 1.59, 1.61, 1.07, 1.09)
    return m


def _lustro():
    m = Mebel('Lazienka_Lustro', 'lazienka', na_scianie=True, kolizja=False)
    m.czesc('Mosiadz').box(XW, XW + 0.02, 1.33, 1.87, 1.15, 1.85)
    m.czesc('Stal_nierdzewna').box(XW + 0.02, XW + 0.025, 1.35, 1.85, 1.17, 1.83)
    m.czesc('Swiatlo_LED').box(XW, XW + 0.015, 1.36, 1.84, 1.145, 1.15)
    return m


def _prysznic():
    sz = Mebel('Lazienka_Prysznic_szyba', 'lazienka')
    sz.czesc('Szklo_prysznic').box(XW + 0.01, XW + 1.00, YP, YP + 0.008, 0.0, 2.00)
    sz.czesc('Mosiadz').box(XW + 0.01, XW + 1.00, YP - 0.004, YP + 0.012, 0.0, 0.02)
    sz.czesc('Mosiadz').box(XW + 0.98, XW + 0.995, YP + 0.008, YN, 1.985, 2.0)
    d = Mebel('Lazienka_Deszczownica', 'lazienka', kolizja=False)
    r = d.czesc('Mosiadz')
    r.box(XW, XW + 0.40, 2.70, 2.72, 2.10, 2.12)
    r.cyl(XW + 0.40, 2.71, 0.125, 2.06, 2.08, n=40)
    r.box(XW, XW + 0.03, 2.66, 2.78, 1.05, 1.15)
    r.box(XW + 0.03, XW + 0.08, 2.70, 2.72, 1.09, 1.11)
    r.box(XW, XW + 0.025, 2.85, 2.87, 1.00, 1.90)
    r.box(XW + 0.025, XW + 0.06, 2.84, 2.88, 1.55, 1.80)
    o = Mebel('Lazienka_Odplyw', 'lazienka', kolizja=False)
    o.czesc('Stal_nierdzewna').box(XW + 0.30, XE - 0.30, YN - 0.12, YN - 0.06, 0.008, 0.010)
    return [sz, d, o]


def _sciana(t, f, os_, stala, kier, u0, u1, z0=0.0, z1=H):
    g0, g1 = sorted((stala, stala + kier * 0.008))
    p0, p1 = sorted((stala + kier * 0.008, stala + kier * 0.0085))
    def b(m, a0, a1, d0, d1, c0, c1):
        m.box(d0, d1, a0, a1, c0, c1) if os_ == 'x' else m.box(a0, a1, d0, d1, c0, c1)
    b(t, u0, u1, g0, g1, z0, z1)
    u = u0 + 0.60
    while u < u1 - 0.01:
        b(f, u - 0.001, u + 0.001, p0, p1, z0, z1); u += 0.60
    z = z0 + 1.20
    while z < z1 - 0.01:
        b(f, u0, u1, p0, p1, z - 0.001, z + 0.001); z += 1.20


def _plytki():
    m = Mebel('Lazienka_Plytki', 'lazienka', na_scianie=True, kolizja=False)
    t = m.czesc('Trawertyn'); f = m.czesc('Fuga')
    _sciana(t, f, 'x', XW, 1, YP, YN - 0.008)
    _sciana(t, f, 'y', YN, -1, XW, XE)
    _sciana(t, f, 'x', XE, -1, YP, YN - 0.008)
    _sciana(t, f, 'x', XW, 1, 1.28, YP)
    return m


def obiekty():
    return [_urzadzenie('Lazienka_Pralka', 0.0), _urzadzenie('Lazienka_Suszarka', 0.87), _lacznik(), _szafka_niska(), _polki(),
            *_wc(), _umywalka(), _lustro(), *_prysznic(), _plytki()]
