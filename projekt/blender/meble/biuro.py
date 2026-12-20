from siatka import M, Mebel
from geom import H
from meble._pomoc import Uklad, front_shaker

B1 = (3.192, 3.892, 5.20, 6.40)
B2 = (3.192, 3.892, 4.00, 5.20)
BLAT_Z = 0.75
MAPA_Y0, MAPA_Y1, MAPA_Z0, MAPA_Z1, SCIANA = 4.80, 6.30, 1.00, 2.00, 5.149

KONTYNENTY = [
    [(-165, 65), (-140, 70), (-95, 72), (-80, 62), (-60, 50), (-75, 35), (-80, 25), (-97, 18), (-90, 15), (-105, 20), (-117, 32), (-125, 48), (-140, 60)],
    [(-55, 60), (-45, 60), (-20, 72), (-30, 82), (-60, 80)],
    [(-80, 10), (-60, 8), (-35, -7), (-40, -22), (-55, -35), (-68, -55), (-75, -45), (-72, -18), (-81, -5)],
    [(-10, 36), (0, 43), (-9, 44), (-5, 48), (5, 53), (8, 58), (5, 62), (15, 70), (30, 70), (40, 65), (40, 45), (28, 40), (20, 38), (12, 44), (10, 38)],
    [(-17, 15), (-10, 30), (10, 37), (32, 31), (43, 12), (51, 12), (40, -15), (35, -25), (20, -35), (12, -17), (9, 4), (-8, 5)],
    [(40, 65), (60, 72), (100, 78), (140, 72), (180, 68), (160, 60), (140, 50), (122, 30), (108, 18), (105, 10), (100, 2), (95, 15), (78, 8), (72, 20), (58, 24), (48, 30), (40, 45)],
    [(113, -22), (130, -12), (142, -11), (153, -27), (146, -38), (135, -34), (115, -34)],
]
MIEJSCA = {'Łódź': (19.5, 51.8), 'Paryż': (2.35, 48.9), 'Rzym': (12.5, 41.9), 'Barcelona': (2.2, 41.4),
           'Londyn': (-0.1, 51.5), 'Lizbona': (-9.1, 38.7), 'Ateny': (23.7, 38.0), 'Praga': (14.4, 50.1),
           'Wiedeń': (16.4, 48.2), 'Split': (16.4, 43.5), 'Reykjavik': (-21.9, 64.1), 'Nowy Jork': (-74.0, 40.7),
           'Tokio': (139.7, 35.7), 'Bangkok': (100.5, 13.7), 'Teneryfa': (-16.5, 28.3)}


def _uv(lon, lat):
    return (lon + 180) / 360 * (MAPA_Y1 - MAPA_Y0), (lat + 60) / 145 * (MAPA_Z1 - MAPA_Z0)


def _na_sciane(m, odsuniecie):
    m.v = [[round(SCIANA - odsuniecie - w, 4), round(MAPA_Y1 - u, 4), round(MAPA_Z0 + v, 4)] for u, v, w in m.v]
    m.f = [list(reversed(f)) for f in m.f]
    return m


def _mapa():
    ob = Mebel('Biuro_Mapa_swiata', 'biuro', na_scianie=True, kolizja=False)
    ob.czesci['Orzech'] = _na_sciane(M().box(-0.02, MAPA_Y1 - MAPA_Y0 + 0.02, -0.02, MAPA_Z1 - MAPA_Z0 + 0.02, 0.0, 0.025), 0.0)
    ob.czesci['Mapa_swiata'] = _na_sciane(M().box(0.0, MAPA_Y1 - MAPA_Y0, 0.0, MAPA_Z1 - MAPA_Z0, 0.0, 0.003), 0.025)
    lad = M()
    for k in KONTYNENTY:
        lad.poly([_uv(*p) for p in k], 0.0, 0.002)
    ob.czesci['Mapa_lad'] = _na_sciane(lad, 0.028)
    pin, foto = M(), M()
    for i, (lon, lat) in enumerate(MIEJSCA.values()):
        u, v = _uv(lon, lat)
        pin.cyl(u, v, 0.008, 0.0, 0.02, n=16)
        du = 0.05 if i % 2 else -0.11
        dv = 0.04 if (i // 2) % 2 else -0.08
        foto.box(u + du, u + du + 0.06, v + dv, v + dv + 0.045, 0.0, 0.002)
    ob.czesci['Pinezka'] = _na_sciane(pin, 0.03)
    ob.czesci['Zdjecie'] = _na_sciane(foto, 0.031)
    return ob


def _biurko(nazwa, x0, x1, y0, y1):
    m = Mebel(nazwa, 'biuro')
    d = m.czesc('Dab_jasny'); n = m.czesc('Fronty_biale_shaker')
    d.box(x0, x1, y0, y1, BLAT_Z - 0.025, BLAT_Z)
    for xa, ya in ((x0 + 0.04, y0 + 0.04), (x1 - 0.08, y0 + 0.04), (x0 + 0.04, y1 - 0.08), (x1 - 0.08, y1 - 0.08)):
        n.box(xa, xa + 0.04, ya, ya + 0.04, 0.0, BLAT_Z - 0.025)
    return m


def _monitor(nazwa, cx, cy, kierunek):
    m = Mebel(nazwa, 'biuro', kolizja=False)
    c = m.czesc('Czarny_mat'); e = m.czesc('Ekran')
    w = 0.61
    if kierunek == 'y':
        c.box(cx - w / 2, cx + w / 2, cy, cy + 0.02, BLAT_Z + 0.12, BLAT_Z + 0.48)
        e.box(cx - w / 2 + 0.01, cx + w / 2 - 0.01, cy - 0.002, cy, BLAT_Z + 0.13, BLAT_Z + 0.47)
        c.box(cx - 0.02, cx + 0.02, cy + 0.02, cy + 0.04, BLAT_Z, BLAT_Z + 0.30)
        c.box(cx - 0.12, cx + 0.12, cy - 0.06, cy + 0.12, BLAT_Z, BLAT_Z + 0.008)
    else:
        c.box(cx - 0.02, cx, cy - w / 2, cy + w / 2, BLAT_Z + 0.12, BLAT_Z + 0.48)
        e.box(cx, cx + 0.002, cy - w / 2 + 0.01, cy + w / 2 - 0.01, BLAT_Z + 0.13, BLAT_Z + 0.47)
        c.box(cx - 0.04, cx - 0.02, cy - 0.02, cy + 0.02, BLAT_Z, BLAT_Z + 0.30)
        c.box(cx - 0.12, cx + 0.06, cy - 0.12, cy + 0.12, BLAT_Z, BLAT_Z + 0.008)
    return m


def _krzeslo(nazwa, cx, cy):
    m = Mebel(nazwa, 'biuro')
    c = m.czesc('Czarny_mat'); t = m.czesc('Tkanina_bezowa')
    for dx, dy in ((0.28, 0), (-0.28, 0), (0, 0.28), (0, -0.28)):
        c.box(min(cx, cx + dx) - 0.015, max(cx, cx + dx) + 0.015, min(cy, cy + dy) - 0.015, max(cy, cy + dy) + 0.015, 0.03, 0.06)
    c.cyl(cx, cy, 0.025, 0.06, 0.42)
    t.box(cx - 0.25, cx + 0.25, cy - 0.24, cy + 0.24, 0.42, 0.49)
    return m


def _oparcie(m, cx, cy, os_, znak):
    c = m.czesc('Czarny_mat'); t = m.czesc('Tkanina_bezowa')
    if os_ == 'y':
        y = cy + znak * 0.26
        t.box(cx - 0.23, cx + 0.23, min(y, y + znak * 0.05), max(y, y + znak * 0.05), 0.55, 1.05)
        c.box(cx - 0.02, cx + 0.02, min(cy + znak * 0.2, y), max(cy + znak * 0.2, y), 0.42, 0.60)
    else:
        x = cx + znak * 0.26
        t.box(min(x, x + znak * 0.05), max(x, x + znak * 0.05), cy - 0.23, cy + 0.23, 0.55, 1.05)
        c.box(min(cx + znak * 0.2, x), max(cx + znak * 0.2, x), cy - 0.02, cy + 0.02, 0.42, 0.60)


def _tablica():
    m = Mebel('Biuro_Tablica_korkowa', 'biuro', na_scianie=True, kolizja=False)
    o = m.czesc('Dab_jasny'); k = m.czesc('Korek'); z = m.czesc('Zdjecie'); p = m.czesc('Pinezka')
    y0, y1 = B2[3] - 0.59, B1[2] + 0.59
    o.box(3.192, 3.212, y0, y1, 1.25, 1.95)
    k.box(3.212, 3.217, y0 + 0.02, y1 - 0.02, 1.27, 1.93)
    for i, (y, zz) in enumerate(((4.75, 1.75), (5.00, 1.80), (5.25, 1.70), (5.50, 1.78), (4.85, 1.40), (5.20, 1.35), (5.55, 1.42))):
        z.box(3.217, 3.219, y, y + 0.15 - (i % 2) * 0.04, zz, zz + 0.10)
        p.box(3.217, 3.227, y + 0.04, y + 0.055, zz + 0.075, zz + 0.09)
    return m


def _szafa_wneka():
    m = Mebel('Biuro_Szafa_wneka', 'biuro')
    k = Uklad(m.czesc('Fronty_biale_shaker'), '+y', 0.0, 2.548); r = Uklad(m.czesc('Mosiadz'), '+y', 0.0, 2.548)
    x0, x1, xs = 4.19, 5.14, 4.665
    k.box(x0, x1, 0.0, 0.60, 0.0, H)
    for a, b, l in ((x0, xs, 'pionowy_p'), (xs, x1, 'pionowy_l')):
        front_shaker(k, r, a, b, 0.0, 2.20, 0.60, l, ramka=0.07)
        front_shaker(k, r, a, b, 2.20, H, 0.60, 'poziomy', ramka=0.05)
    return m


def _regal():
    m = Mebel('Biuro_Regal', 'biuro')
    Y = 3.209
    f = Uklad(m.czesc('Fronty_biale_shaker'), '+y', 0.0, Y); r = Uklad(m.czesc('Mosiadz'), '+y', 0.0, Y)
    o = Uklad(m.czesc('Dab_jasny'), '+y', 0.0, Y); ks = Uklad(m.czesc('Ksiazki'), '+y', 0.0, Y)
    c = Uklad(m.czesc('Ceramika_biala'), '+y', 0.0, Y); zl = Uklad(m.czesc('Zielen_liscie'), '+y', 0.0, Y)
    x0, x1, xs = 3.192, 4.18, 3.80
    f.box(x0, x1, 0.0, 0.26, 0.0, 0.80)
    front_shaker(f, r, x0, xs, 0.0, 0.80, 0.26, 'poziomy')
    front_shaker(f, r, xs, x1, 0.0, 0.80, 0.26, 'poziomy')
    o.box(x0, x0 + 0.025, 0.0, 0.30, 0.80, H); o.box(x1 - 0.025, x1, 0.0, 0.30, 0.80, H)
    o.box(x0, x1, 0.0, 0.30, H - 0.025, H)
    o.box(xs - 0.0125, xs + 0.0125, 0.0, 0.30, 0.80, 1.60)
    for z, a, b in ((0.80, x0, x1), (1.20, x0, xs), (1.60, x0, x1), (2.00, xs, x1), (2.20, x0, xs)):
        o.box(a, b, 0.0, 0.30, z, z + 0.025)
    for z, a, n in ((0.825, x0 + 0.03, 12), (1.625, xs + 0.02, 8), (2.225, x0 + 0.03, 15)):
        for i in range(n):
            sz = 0.024 + (i * 7 % 5) * 0.005; h = 0.21 + (i * 3 % 4) * 0.025
            ks.box(a, a + sz, 0.04, 0.26, z, z + h); a += sz + 0.003
    c.box(3.93, 4.03, 0.10, 0.20, 0.825, 1.05)
    c.box(3.30, 3.42, 0.09, 0.21, 1.225, 1.36)
    zl.box(3.95, 4.10, 0.08, 0.23, 2.025, 2.18)
    return m


def _lampka(nazwa, x, y):
    m = Mebel(nazwa, 'biuro', kolizja=False)
    r = m.czesc('Mosiadz'); l = m.czesc('Swiatlo_LED')
    r.cyl(x, y, 0.07, BLAT_Z, BLAT_Z + 0.015, n=24)
    r.cyl(x, y, 0.008, BLAT_Z + 0.015, BLAT_Z + 0.40)
    r.cyl(x, y, 0.08, BLAT_Z + 0.36, BLAT_Z + 0.45, n=24)
    l.cyl(x, y, 0.07, BLAT_Z + 0.359, BLAT_Z + 0.36, n=24)
    return m


def _dywan():
    m = Mebel('Biuro_Dywan', 'biuro', kolizja=False)
    m.czesc('Juta').box(3.85, 5.05, 4.10, 6.30, 0.008, 0.018)
    return m


def obiekty():
    k1 = _krzeslo('Biuro_Krzeslo_1', 4.20, 5.85); _oparcie(k1, 4.20, 5.85, 'x', +1)
    k2 = _krzeslo('Biuro_Krzeslo_2', 4.20, 4.90); _oparcie(k2, 4.20, 4.90, 'x', +1)
    return [
        _biurko('Biuro_Biurko_1', *B1), _biurko('Biuro_Biurko_2', *B2), k1, k2,
        _monitor('Biuro_Monitor_1', 3.33, 5.85, 'x'), _monitor('Biuro_Monitor_2', 3.33, 4.85, 'x'),
        _lampka('Biuro_Lampka_1', 3.32, 6.28), _lampka('Biuro_Lampka_2', 3.32, 4.12),
        _mapa(), _tablica(), _szafa_wneka(), _regal(), _dywan(),
    ]
