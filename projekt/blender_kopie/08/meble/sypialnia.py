from siatka import Mebel
from meble._pomoc import Uklad, front_shaker, nogi

LX0, LX1, LY0, LY1 = 0.0, 2.10, 4.47, 6.17
POLKA_Z = 1.15


def _lozko():
    m = Mebel('Sypialnia_Lozko', 'sypialnia')
    o = m.czesc('Orzech'); t = m.czesc('Len_owsiany'); mt = m.czesc('Materac_bialy'); po = m.czesc('Len_bialy')
    k = m.czesc('Welna_wzor')
    t.box(LX0 + 0.005, LX0 + 0.09, LY0, LY1, 0.0, 1.05)
    nogi(o, LX0 + 0.09, LX1, LY0, LY1, 0.0, 0.12, g=0.05, wciecie=0.04)
    o.box(LX0 + 0.09, LX1, LY0, LY1, 0.12, 0.30)
    mx0, my0 = LX0 + 0.10, (LY0 + LY1) / 2 - 0.80
    mt.box(mx0, mx0 + 2.00, my0, my0 + 1.60, 0.30, 0.52)
    po.box(mx0 + 0.45, mx0 + 2.02, my0 - 0.02, my0 + 1.62, 0.52, 0.58)
    for y in (my0 + 0.08, my0 + 0.84):
        po.box(mx0 + 0.04, mx0 + 0.40, y, y + 0.68, 0.52, 0.66)
    k.box(mx0 + 1.45, mx0 + 1.95, my0 - 0.03, my0 + 1.63, 0.58, 0.60)
    return m


def _szafa():
    m = Mebel('Sypialnia_Szafa_PAX', 'sypialnia')
    k = m.czesc('Fronty_biale_shaker'); r = m.czesc('Mosiadz')
    u = Uklad(k, '+y', 0.0, 3.209); ur = Uklad(r, '+y', 0.0, 3.209)
    u.box(0.0, 2.00, 0.0, 0.58, 0.0, 2.36)
    front_shaker(u, None, 0.0, 1.01, 0.02, 2.34, 0.62, ramka=0.08)
    front_shaker(u, None, 0.99, 2.00, 0.02, 2.34, 0.585, ramka=0.08)
    u.box(0.0, 2.00, 0.58, 0.66, 2.34, 2.36)
    for a in (0.90, 1.08):
        ur.box(a, a + 0.015, 0.642 if a < 1 else 0.607, 0.65 if a < 1 else 0.615, 0.95, 1.35)
    return m


def _szafka_nocna(nazwa, y0):
    m = Mebel(nazwa, 'sypialnia', otwor_na_gniazdko=True)
    o = m.czesc('Orzech'); r = m.czesc('Mosiadz')
    nogi(o, 0.02, 0.42, y0, y0 + 0.40, 0.0, 0.15, g=0.03, wciecie=0.03)
    o.box(0.02, 0.42, y0, y0 + 0.40, 0.15, 0.50)
    o.box(0.42, 0.432, y0 + 0.01, y0 + 0.39, 0.32, 0.48)
    r.box(0.432, 0.445, y0 + 0.17, y0 + 0.23, 0.40, 0.41)
    return m


def _polka():
    m = Mebel('Sypialnia_Polka', 'sypialnia', na_scianie=True)
    o = m.czesc('Orzech'); r = m.czesc('Mosiadz')
    cy = (LY0 + LY1) / 2
    o.box(0.0, 0.20, cy - 0.70, cy + 0.70, POLKA_Z - 0.03, POLKA_Z)
    for y in (cy - 0.55, cy + 0.55):
        r.box(0.0, 0.17, y - 0.008, y + 0.008, POLKA_Z - 0.09, POLKA_Z - 0.03)
    return m


def _rzutnik():
    m = Mebel('Sypialnia_Rzutnik', 'sypialnia', kolizja=False)
    b = m.czesc('AGD_biale'); c = m.czesc('Ekran')
    cy = (LY0 + LY1) / 2 + 0.35
    b.box(0.03, 0.19, cy - 0.10, cy + 0.10, POLKA_Z, POLKA_Z + 0.12)
    c.box(0.19, 0.195, cy - 0.03, cy + 0.03, POLKA_Z + 0.03, POLKA_Z + 0.09)
    return m


def _kinkiet(nazwa, y):
    m = Mebel(nazwa, 'sypialnia', na_scianie=True, kolizja=False)
    r = m.czesc('Mosiadz'); p = m.czesc('Papier_lampa')
    r.box(0.0, 0.02, y - 0.04, y + 0.04, 1.39, 1.46)
    r.box(0.0, 0.22, y - 0.006, y + 0.006, 1.42, 1.432)
    p.cyl(0.25, y, 0.09, 1.30, 1.45, n=28)
    return m


def _dywan():
    m = Mebel('Sypialnia_Dywan', 'sypialnia', kolizja=False)
    m.czesc('Welna_kremowa').box(0.95, 2.95, 3.92, 6.92, 0.008, 0.022)
    return m


def _zaslony():
    m = Mebel('Sypialnia_Zaslony', 'sypialnia', kolizja=False, na_scianie=True)
    t = m.czesc('Len_bialy'); r = m.czesc('Mosiadz')
    r.box(1.42, 2.90, 6.96, 6.975, 2.43, 2.445)
    for x0 in (1.43, 2.60):
        for i in range(6):
            a = x0 + i * 0.045
            t.box(a, a + 0.04, 6.95 + (i % 2) * 0.03, 6.98 + (i % 2) * 0.03, 0.01, 2.43)
    return m


def obiekty():
    return [_lozko(), _szafa(), _szafka_nocna('Sypialnia_Szafka_nocna_1', LY0 - 0.44),
            _szafka_nocna('Sypialnia_Szafka_nocna_2', LY1 + 0.04), _polka(), _rzutnik(),
            _kinkiet('Sypialnia_Kinkiet_1', LY0 - 0.24), _kinkiet('Sypialnia_Kinkiet_2', LY1 + 0.24), _dywan(), _zaslony()]
