from siatka import Mebel
from geom import H
from meble._pomoc import Uklad, front_shaker

FR, MO, BL = 'Orzech', 'Mosiadz', 'Blat_bialy'
CORP = 0.56
COKOL = 0.10
BLAT0, BLAT1 = 0.88, 0.92
GORNE0, GORNE1, GORNE_D = 1.45, H, 0.35
XA0, XA1 = 5.27, 7.046
XB, YB0, YB1 = 7.836, 0.632, 2.632


def _szafka_dolna(nazwa, orient, origin, u0, u1, uklad, **kw):
    m = Mebel(nazwa, 'salon', **kw)
    k = Uklad(m.czesc(FR), orient, *origin); r = Uklad(m.czesc(MO), orient, *origin)
    k.box(u0, u1, 0.0, CORP - 0.06, 0.0, COKOL)
    k.box(u0, u1, 0.0, CORP, COKOL, BLAT0)
    if uklad == 'drzwi':
        front_shaker(k, r, u0, u1, COKOL, BLAT0, CORP, 'poziomy')
    elif uklad == 'szuflady':
        for z0, z1 in ((COKOL, 0.37), (0.37, 0.64), (0.64, BLAT0)):
            front_shaker(k, r, u0, u1, z0, z1, CORP, 'poziomy')
    elif uklad == 'piekarnik':
        front_shaker(k, r, u0, u1, COKOL, 0.30, CORP, 'poziomy')
    elif uklad == 'cargo':
        front_shaker(k, r, u0, u1, COKOL, BLAT0, CORP, 'pionowy_p')
    return m


def _szafka_gorna(nazwa, orient, origin, u0, u1, z0=GORNE0, z1=GORNE1, d=GORNE_D, uchwyt='pionowy_dol', **kw):
    m = Mebel(nazwa, 'salon', na_scianie=True, **kw)
    k = Uklad(m.czesc(FR), orient, *origin); r = Uklad(m.czesc(MO), orient, *origin)
    k.box(u0, u1, 0.0, d - 0.02, z0, z1)
    front_shaker(k, r, u0, u1, z0, z1, d - 0.02, uchwyt)
    return m


def _blat(nazwa, orient, origin, u0, u1, dziura=None):
    m = Mebel(nazwa, 'salon', kolizja=False)
    b = Uklad(m.czesc(BL), orient, *origin)
    if dziura:
        a0, a1, d0, d1 = dziura
        b.box(u0, a0, 0.0, 0.62, BLAT0, BLAT1); b.box(a1, u1, 0.0, 0.62, BLAT0, BLAT1)
        b.box(a0, a1, 0.0, d0, BLAT0, BLAT1); b.box(a0, a1, d1, 0.62, BLAT0, BLAT1)
    else:
        b.box(u0, u1, 0.0, 0.62, BLAT0, BLAT1)
    return m


def _lodowka():
    m = Mebel('Kuchnia_Lodowka', 'salon')
    s = m.czesc('Stal_nierdzewna'); c = m.czesc('Czarny_mat')
    x0, x1, y0, y1 = 5.275, 5.875, 0.005, 0.655
    s.box(x0, x1, y0, y1 - 0.07, 0.0, 1.90)
    s.box(x0, x1, y1 - 0.07, y1 - 0.005, 0.02, 1.13)
    s.box(x0, x1, y1 - 0.07, y1 - 0.005, 1.14, 1.90)
    c.box(x0, x1, y1 - 0.07, y1 - 0.01, 1.13, 1.14)
    c.box(x0, x1, y1 - 0.07, y1 - 0.01, 0.0, 0.02)
    for z0, z1 in ((0.75, 1.05), (1.22, 1.52)):
        s.box(x1 - 0.06, x1 - 0.045, y1 - 0.005, y1, z0, z1)
    return m


def _zmywarka():
    m = Mebel('Kuchnia_Zmywarka', 'salon')
    k = Uklad(m.czesc(FR), '+y'); r = Uklad(m.czesc(MO), '+y'); c = Uklad(m.czesc('Czarny_mat'), '+y')
    u0, u1 = 5.90, 6.50
    c.box(u0, u1, 0.0, CORP - 0.06, 0.0, COKOL)
    c.box(u0 + 0.01, u1 - 0.01, 0.0, CORP, COKOL, BLAT0 - 0.01)
    front_shaker(k, r, u0, u1, COKOL, BLAT0, CORP, 'poziomy')
    return m


def _zlew():
    m = _szafka_dolna('Kuchnia_Zlew', '+y', (0, 0), 6.50, XA1, 'drzwi', otwor_na_gniazdko=True)
    s = m.czesc('Ceramika_biala'); kr = m.czesc(MO)
    x0, x1, y0, y1 = 6.565, 6.985, 0.10, 0.52
    s.box(x0, x1, y0, y1, BLAT0 - 0.20, BLAT0 - 0.18)
    s.box(x0, x0 + 0.015, y0, y1, BLAT0 - 0.20, BLAT1)
    s.box(x1 - 0.015, x1, y0, y1, BLAT0 - 0.20, BLAT1)
    s.box(x0 + 0.015, x1 - 0.015, y0, y0 + 0.015, BLAT0 - 0.20, BLAT1)
    s.box(x0 + 0.015, x1 - 0.015, y1 - 0.015, y1, BLAT0 - 0.20, BLAT1)
    kr.cyl(6.775, 0.06, 0.022, BLAT1, BLAT1 + 0.33)
    kr.box(6.765, 6.785, 0.06, 0.30, BLAT1 + 0.31, BLAT1 + 0.33)
    kr.box(6.768, 6.782, 0.28, 0.30, BLAT1 + 0.22, BLAT1 + 0.31)
    kr.box(6.80, 6.86, 0.05, 0.07, BLAT1 + 0.12, BLAT1 + 0.135)
    return m


def _plyta():
    m = Mebel('Kuchnia_Plyta', 'salon', kolizja=False)
    c = m.czesc('Ekran'); r = m.czesc('Stal_nierdzewna')
    c.box(XB - 0.57, XB - 0.05, 0.94, 1.52, BLAT1, BLAT1 + 0.006)
    for x, y, rr in ((XB - 0.20, 1.08, 0.09), (XB - 0.20, 1.38, 0.09), (XB - 0.42, 1.08, 0.11), (XB - 0.42, 1.38, 0.08)):
        r.cyl(x, y, rr, BLAT1 + 0.006, BLAT1 + 0.0065, n=32)
        c.cyl(x, y, rr - 0.004, BLAT1 + 0.0065, BLAT1 + 0.007, n=32)
    return m


def _piekarnik():
    m = Mebel('Kuchnia_Piekarnik', 'salon', kolizja=False)
    c = Uklad(m.czesc('Ekran'), '-x', XB, 0); s = Uklad(m.czesc('Stal_nierdzewna'), '-x', XB, 0)
    c.box(0.937, 1.527, CORP, CORP + 0.02, 0.30, 0.87)
    s.box(0.99, 1.47, CORP + 0.02, CORP + 0.05, 0.80, 0.815)
    s.box(0.937, 1.527, CORP, CORP + 0.02, 0.80, 0.87)
    return m


def _okap():
    m = Mebel('Kuchnia_Okap', 'salon', na_scianie=True)
    s = Uklad(m.czesc('Stal_nierdzewna'), '-x', XB, 0); l = Uklad(m.czesc('Swiatlo_LED'), '-x', XB, 0)
    s.box(0.935, 1.529, 0.0, 0.30, 1.50, 1.62)
    s.box(0.935, 1.529, 0.30, 0.46, 1.50, 1.53)
    l.box(1.10, 1.36, 0.36, 0.42, 1.499, 1.50)
    return m


def _ekspres():
    m = Mebel('Kuchnia_Ekspres', 'salon', kolizja=False)
    c = Uklad(m.czesc('Czarny_mat'), '-x', XB, 0); s = Uklad(m.czesc('Stal_nierdzewna'), '-x', XB, 0)
    c.box(2.20, 2.44, 0.10, 0.48, BLAT1, BLAT1 + 0.37)
    s.box(2.21, 2.43, 0.48, 0.49, BLAT1 + 0.22, BLAT1 + 0.35)
    s.box(2.27, 2.37, 0.40, 0.48, BLAT1 + 0.13, BLAT1 + 0.16)
    s.box(2.22, 2.42, 0.36, 0.50, BLAT1, BLAT1 + 0.015)
    c.cyl(2.32, 0.42, 0.035, BLAT1 + 0.015, BLAT1 + 0.10)
    return m


def _kafle(nazwa, os_, u0, u1, d0, d1):
    m = Mebel(nazwa, 'salon', kolizja=False, na_scianie=True)
    p = m.czesc('Plytka_zielona'); f = m.czesc('Fuga_jasna')
    def b(c, a0, a1, z0, z1, e0, e1):
        c.box(a0, a1, e0, e1, z0, z1) if os_ == 'x' else c.box(e0, e1, a0, a1, z0, z1)
    b(p, u0, u1, BLAT1, GORNE0, d0, d1)
    g0, g1 = (d1, d1 + 0.0005) if d1 - d0 > 0 and d0 < 0.5 else (d0 - 0.0005, d0)
    u = u0 + 0.10
    while u < u1 - 0.01:
        b(f, u - 0.001, u + 0.001, BLAT1, GORNE0, g0, g1); u += 0.10
    z = BLAT1 + 0.10
    while z < GORNE0 - 0.01:
        b(f, u0, u1, z - 0.001, z + 0.001, g0, g1); z += 0.10
    return m


def _plytki():
    return [_kafle('Kuchnia_Plytki_A', 'x', 5.90, XA1, 0.0, 0.008), _kafle('Kuchnia_Plytki_B', 'y', YB0, YB1, XB - 0.008, XB)]


def _polki_otwarte():
    m = Mebel('Kuchnia_Polki_otwarte', 'salon', na_scianie=True)
    o = m.czesc('Orzech')
    for z in (1.55, 1.90):
        o.box(6.52, XA1 - 0.01, 0.0, 0.25, z, z + 0.04)
    return m


def _led():
    a = Mebel('Kuchnia_LED_A', 'salon', kolizja=False)
    a.czesc('Swiatlo_LED').box(5.92, 6.48, 0.26, 0.28, GORNE0 - 0.004, GORNE0)
    b = Mebel('Kuchnia_LED_B', 'salon', kolizja=False)
    l = b.czesc('Swiatlo_LED')
    l.box(XB - 0.28, XB - 0.26, YB0 + 0.02, 0.92, GORNE0 - 0.004, GORNE0)
    l.box(XB - 0.28, XB - 0.26, 1.55, YB1 - 0.02, GORNE0 - 0.004, GORNE0)
    return [a, b]


def _panel_boczny():
    m = Mebel('Kuchnia_Panel_boczny', 'salon')
    m.czesc(FR).box(5.88, 5.90, 0.0, 0.66, 0.0, GORNE1)
    return m


def obiekty():
    B = ('-x', (XB, 0))
    return [
        _lodowka(), _panel_boczny(), _zmywarka(), _zlew(),
        _szafka_gorna('Kuchnia_Gorna_nad_lodowka', '+y', (0, 0), 5.275, 5.88, z0=1.92, d=0.66, uchwyt='poziomy'),
        _szafka_gorna('Kuchnia_Gorna_A', '+y', (0, 0), 5.90, 6.50),
        _polki_otwarte(),
        _blat('Kuchnia_Ciag_A_blat', '+y', (0, 0), 5.90, XA1, dziura=(6.58, 6.97, 0.115, 0.505)),
        _szafka_dolna('Kuchnia_Cargo', *B, YB0, 0.932, 'cargo'),
        _szafka_dolna('Kuchnia_Pod_plyta', *B, 0.932, 1.532, 'piekarnik'),
        _szafka_dolna('Kuchnia_Szuflady', *B, 1.532, 2.132, 'szuflady'),
        _szafka_dolna('Kuchnia_Szafka_50', *B, 2.132, YB1, 'drzwi'),
        _blat('Kuchnia_Ciag_B_blat', *B, YB0, YB1),
        _szafka_gorna('Kuchnia_Gorna_B1', *B, YB0, 0.932),
        _szafka_gorna('Kuchnia_Gorna_nad_okapem', *B, 0.932, 1.532, z0=1.62, otwor_na_gniazdko=True),
        _szafka_gorna('Kuchnia_Gorna_B2', *B, 1.532, 2.132),
        _szafka_gorna('Kuchnia_Gorna_B3', *B, 2.132, YB1),
        _plyta(), _piekarnik(), _okap(), _ekspres(),
    ] + _plytki() + _led()
