from siatka import Mebel
from meble._pomoc import Uklad, front_shaker

BX0, BX1, BY0, BY1 = 6.236, 7.836, 2.632, 3.30
KORPUS_Y1 = 3.032
BLAT0, BLAT1 = 0.88, 0.92
FR, MO = 'Fronty_biale_shaker', 'Mosiadz'
LAMPA_X, LAMPA_Y = 6.95, 2.97


def _blat_barowy():
    m = Mebel('Jadalnia_Blat_barowy', 'salon')
    k = m.czesc(FR); b = m.czesc('Blat_bialy'); o = m.czesc('Orzech')
    y0 = BY0 + 0.022
    k.box(BX0, BX1, y0 + 0.06, KORPUS_Y1, 0.0, 0.10)
    k.box(BX0, BX1, y0, KORPUS_Y1, 0.10, BLAT0)
    for i in range(int((BX1 - BX0) / 0.03)):
        x = BX0 + i * 0.03
        o.box(x + 0.004, x + 0.026, KORPUS_Y1, KORPUS_Y1 + 0.012, 0.10, BLAT0)
    b.box(BX0 - 0.02, BX1, BY0, KORPUS_Y1 + 0.012, BLAT0, BLAT1)
    n = Mebel('Jadalnia_Blat_barowy_nawis', 'salon', kolizja=False)
    n.czesc('Blat_bialy').box(BX0 - 0.02, BX1, KORPUS_Y1 + 0.012, BY1, BLAT0, BLAT1)
    f = Mebel('Jadalnia_Blat_barowy_fronty', 'salon', kolizja=False)
    u = Uklad(f.czesc(FR), '-y', 0.0, y0); ur = Uklad(f.czesc(MO), '-y', 0.0, y0)
    w = (7.216 - BX0) / 2
    for i in range(2):
        front_shaker(u, ur, BX0 + i * w, BX0 + (i + 1) * w, 0.10, BLAT0, 0.0, 'poziomy')
    return [m, n, f]


def _hoker(nazwa, cx):
    m = Mebel(nazwa, 'salon')
    o = m.czesc('Orzech'); t = m.czesc('Len_owsiany'); r = m.czesc(MO)
    cy = 3.32
    for dx, dy in ((-0.13, -0.13), (0.13, -0.13), (-0.13, 0.13), (0.13, 0.13)):
        o.box(cx + dx - 0.015, cx + dx + 0.015, cy + dy - 0.015, cy + dy + 0.015, 0.0, 0.64)
    r.box(cx - 0.14, cx + 0.14, cy - 0.145, cy - 0.125, 0.22, 0.235)
    r.box(cx - 0.14, cx + 0.14, cy + 0.125, cy + 0.145, 0.22, 0.235)
    o.cyl(cx, cy, 0.19, 0.62, 0.65, n=32)
    t.cyl(cx, cy, 0.18, 0.65, 0.68, n=32)
    return m


def _lampa():
    m = Mebel('Jadalnia_Lampa_kula', 'salon', kolizja=False)
    p = m.czesc('Papier_lampa'); c = m.czesc('Czarny_mat')
    p.kula(LAMPA_X, LAMPA_Y, 1.75, 0.25, n=32, m=18)
    c.box(LAMPA_X - 0.003, LAMPA_X + 0.003, LAMPA_Y - 0.003, LAMPA_Y + 0.003, 2.00, 2.635)
    c.box(6.55, LAMPA_X, 3.597, 3.603, 2.63, 2.635)
    c.box(LAMPA_X - 0.003, LAMPA_X + 0.003, LAMPA_Y, 3.60, 2.63, 2.635)
    c.cyl(6.55, 3.60, 0.05, 2.60, 2.64, n=24)
    c.cyl(LAMPA_X, LAMPA_Y, 0.015, 2.62, 2.64)
    return m


def warianty():
    return []


def obiekty():
    return _blat_barowy() + [_hoker('Jadalnia_Hoker_1', 6.70), _hoker('Jadalnia_Hoker_2', 7.30), _lampa()]
