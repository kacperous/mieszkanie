from siatka import Mebel
from meble._pomoc import nogi

OR, LEN = 'Orzech', 'Len_owsiany'
SX0, SX1, SY0, SY1 = 6.626, 7.826, 3.35, 4.15
BLAT_Z = 0.75


def _stol(nazwa, x0, kolizja=True):
    m = Mebel(nazwa, 'salon', kolizja=kolizja)
    o = m.czesc(OR)
    o.box(x0, SX1, SY0, SY1, BLAT_Z - 0.025, BLAT_Z)
    o.box(x0 + 0.06, SX1 - 0.06, SY0 + 0.06, SY0 + 0.08, BLAT_Z - 0.10, BLAT_Z - 0.025)
    o.box(x0 + 0.06, SX1 - 0.06, SY1 - 0.08, SY1 - 0.06, BLAT_Z - 0.10, BLAT_Z - 0.025)
    nogi(o, x0, SX1, SY0, SY1, 0.0, BLAT_Z - 0.025, g=0.05, wciecie=0.05)
    return m


def _krzeslo(nazwa, cx, y_przod, kier):
    m = Mebel(nazwa, 'salon')
    o = m.czesc(OR); t = m.czesc(LEN)
    w, d = 0.45, 0.48
    x0, x1 = cx - w / 2, cx + w / 2
    yp, yt = y_przod, y_przod - kier * d
    y0, y1 = sorted((yp, yt))
    nogi(o, x0, x1, y0, y1, 0.0, 0.44, g=0.035, wciecie=0.02)
    o.box(x0 + 0.01, x1 - 0.01, y0 + 0.01, y1 - 0.01, 0.42, 0.45)
    t.box(x0 + 0.02, x1 - 0.02, y0 + 0.02, y1 - 0.02, 0.45, 0.49)
    b0, b1 = sorted((yt + kier * 0.02, yt + kier * 0.055))
    for x in (x0 + 0.02, x1 - 0.055):
        o.box(x, x + 0.035, b0, b1, 0.45, 0.82)
    o.box(x0 + 0.02, x1 - 0.02, b0 - 0.005, b1 + 0.005, 0.70, 0.82)
    return m


def _krzeslo_szczyt(nazwa):
    m = _krzeslo(nazwa, 0.0, 0.0, +1)
    cy = (SY0 + SY1) / 2
    for cz in m.czesci.values():
        cz.v = [[round(SX0 + y, 4), round(cy - x, 4), z] for x, y, z in cz.v]
    return m


def _lampa():
    m = Mebel('Jadalnia_Lampa_kula', 'salon', kolizja=False)
    p = m.czesc('Papier_lampa'); c = m.czesc('Czarny_mat')
    cx, cy = (SX0 + SX1) / 2, (SY0 + SY1) / 2
    p.kula(cx, cy, 1.70, 0.25, n=32, m=18)
    c.box(cx - 0.003, cx + 0.003, cy - 0.003, cy + 0.003, 1.95, 2.635)
    c.box(6.55, cx, 3.597, 3.603, 2.63, 2.635)
    c.box(cx - 0.003, cx + 0.003, 3.60, cy, 2.63, 2.635)
    c.cyl(6.55, 3.60, 0.05, 2.60, 2.64, n=24)
    c.cyl(cx, cy, 0.015, 2.62, 2.64)
    return m


def _dywan():
    m = Mebel('Jadalnia_Dywan', 'salon', kolizja=False)
    m.czesc('Juta').box(5.526, 7.826, 2.95, 4.55, 0.008, 0.018)
    return m


def warianty():
    return [_stol('Jadalnia_Stol_rozlozony', SX1 - 1.80, kolizja=False)]


def obiekty():
    return warianty() + [
        _stol('Jadalnia_Stol', SX0),
        _krzeslo('Jadalnia_Krzeslo_1', 6.93, SY0, +1), _krzeslo('Jadalnia_Krzeslo_2', 7.53, SY0, +1),
        _krzeslo('Jadalnia_Krzeslo_3', 6.93, SY1, -1), _krzeslo_szczyt('Jadalnia_Krzeslo_4'),
        _lampa(), _dywan(),
    ]
