from siatka import M, Mebel
from meble._pomoc import Uklad, front_shaker

B1 = (3.46, 4.66, 6.20, 6.90)
B2 = (3.192, 3.892, 4.30, 5.50)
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
    y0, y1 = B2[2] + 0.01, B2[3] - 0.01
    o.box(3.192, 3.212, y0, y1, 1.00, 1.80)
    k.box(3.212, 3.217, y0 + 0.02, y1 - 0.02, 1.02, 1.78)
    for i, (y, zz) in enumerate(((4.45, 1.55), (4.70, 1.60), (4.95, 1.50), (5.20, 1.58), (4.55, 1.20), (4.90, 1.15), (5.25, 1.22))):
        z.box(3.217, 3.219, y, y + 0.15 - (i % 2) * 0.04, zz, zz + 0.10)
        p.box(3.217, 3.227, y + 0.04, y + 0.055, zz + 0.075, zz + 0.09)
    return m


def _regal_wneka():
    m = Mebel('Biuro_Regal_wneka', 'biuro')
    f = m.czesc('Fronty_biale_shaker'); r = m.czesc('Mosiadz'); o = m.czesc('Dab_jasny'); ks = m.czesc('Ksiazki')
    u = Uklad(f, '+y', 0.0, 2.548); ur = Uklad(r, '+y', 0.0, 2.548); uo = Uklad(o, '+y', 0.0, 2.548)
    x0, x1 = 4.20, 5.13
    u.box(x0, x1, 0.0, 0.38, 0.0, 0.80)
    w = (x1 - x0) / 2
    for i in range(2):
        front_shaker(u, ur, x0 + i * w, x0 + (i + 1) * w, 0.0, 0.80, 0.38, 'poziomy')
    u.box(x0, x0 + 0.02, 0.0, 0.40, 0.80, 2.30); u.box(x1 - 0.02, x1, 0.0, 0.40, 0.80, 2.30)
    u.box(x0, x1, 0.0, 0.01, 0.80, 2.30)
    for z in (0.80, 1.18, 1.56, 1.94, 2.28):
        uo.box(x0 + 0.02, x1 - 0.02, 0.01, 0.40, z, z + 0.022)
    uk = Uklad(ks, '+y', 0.0, 2.548)
    for z in (0.822, 1.202, 1.582):
        a = x0 + 0.04
        for i in range(14):
            sz = 0.025 + (i * 7 % 5) * 0.006; h = 0.22 + (i * 3 % 4) * 0.03
            uk.box(a, a + sz, 0.05, 0.30, z, z + h); a += sz + 0.003
    return m


def _regal_nisza():
    m = Mebel('Biuro_Regal_nisza', 'biuro')
    o = m.czesc('Dab_jasny'); f = m.czesc('Fronty_biale_shaker')
    x0, x1, y0, y1 = 3.20, 3.75, 3.209, 3.509
    f.box(x0, x0 + 0.02, y0, y1, 0.0, 2.00); f.box(x1 - 0.02, x1, y0, y1, 0.0, 2.00)
    for z in (0.0, 0.40, 0.80, 1.20, 1.60, 1.98):
        o.box(x0 + 0.02, x1 - 0.02, y0, y1, z, z + 0.02)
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
    m.czesc('Juta').box(3.75, 5.05, 4.40, 6.10, 0.008, 0.018)
    return m


def obiekty():
    k1 = _krzeslo('Biuro_Krzeslo_1', 4.10, 5.86); _oparcie(k1, 4.10, 5.86, 'y', -1)
    k2 = _krzeslo('Biuro_Krzeslo_2', 4.20, 4.95); _oparcie(k2, 4.20, 4.95, 'x', +1)
    return [
        _biurko('Biuro_Biurko_1', *B1), _biurko('Biuro_Biurko_2', *B2), k1, k2,
        _monitor('Biuro_Monitor_1', 4.06, 6.72, 'y'), _monitor('Biuro_Monitor_2', 3.33, 4.90, 'x'),
        _lampka('Biuro_Lampka_1', 4.50, 6.70), _lampka('Biuro_Lampka_2', 3.32, 5.38),
        _mapa(), _tablica(), _regal_wneka(), _regal_nisza(), _dywan(),
    ]
