from siatka import Mebel
from geom import H
from meble._pomoc import nogi

LEN, OR = 'Boucle_kremowy', 'Orzech'
KX0, KX1, KY0, KY1 = 6.926, 7.826, 3.85, 5.85
RX0, RX1, RY0, RY1, RZ = 5.29, 5.71, 4.25, 5.45, 0.45
TY = (KY0 + KY1) / 2
TX = 5.29


def _kanapa():
    m = Mebel('Salon_Kanapa', 'salon')
    t = m.czesc(LEN); o = m.czesc(OR); p1 = m.czesc('Tkanina_rdzawa'); p2 = m.czesc('Tkanina_zielona')
    nogi(o, KX0, KX1, KY0, KY1, 0.0, 0.10, g=0.035, wciecie=0.06)
    t.box(KX0, KX1, KY0, KY1, 0.10, 0.25)
    t.box(KX0, KX0 + 0.20, KY0 + 0.15, KY1 - 0.15, 0.25, 0.80)
    for y0, y1 in ((KY0, KY0 + 0.15), (KY1 - 0.15, KY1)):
        t.box(KX0, KX1, y0, y1, 0.25, 0.62)
    n = 3; w = (KY1 - KY0 - 0.30) / n
    for i in range(n):
        a = KY0 + 0.15 + i * w
        t.box(KX0 + 0.20, KX1 - 0.01, a + 0.005, a + w - 0.005, 0.25, 0.43)
        t.box(KX0 + 0.20, KX0 + 0.38, a + 0.01, a + w - 0.01, 0.43, 0.78)
    p1.box(KX0 + 0.36, KX0 + 0.48, KY0 + 0.18, KY0 + 0.60, 0.43, 0.83)
    p2.box(KX0 + 0.36, KX0 + 0.48, KY1 - 0.60, KY1 - 0.18, 0.43, 0.83)
    m.czesc('Welna_wzor').box(KX0 + 0.30, KX1 - 0.05, KY1 - 0.15 - 0.50, KY1 - 0.15, 0.43, 0.45)
    for cz in m.czesci.values():
        cz.v = [[round(KX0 + KX1 - x, 4), y, z] for x, y, z in cz.v]
        cz.f = [list(reversed(f)) for f in cz.f]
    return m


def _rtv():
    m = Mebel('Salon_RTV', 'salon', otwor_na_gniazdko=True)
    o = m.czesc(OR); r = m.czesc('Mosiadz'); c = m.czesc('Czarny_mat')
    nogi(o, RX0, RX1, RY0, RY1, 0.0, 0.12, g=0.03, wciecie=0.04)
    o.box(RX0, RX1, RY0, RY1, 0.12, RZ)
    for i in range(int((RY1 - RY0 - 0.40) / 0.03)):
        y = RY0 + i * 0.03
        o.box(RX1, RX1 + 0.012, y + 0.004, y + 0.026, 0.14, RZ - 0.02)
    c.box(RX1 - 0.30, RX1 + 0.001, RY1 - 0.38, RY1 - 0.02, 0.14, RZ - 0.02)
    r.box(RX1 + 0.01, RX1 + 0.02, RY0 + 0.39, RY0 + 0.40, 0.24, 0.34)
    for y in (RY1 - 0.18, RY1 - 0.34):
        c.box(RX1 - 0.20, RX1 - 0.05, y, y + 0.10, 0.14, 0.19)
    return m


def _ps5():
    m = Mebel('Salon_PS5', 'salon', kolizja=False)
    b = m.czesc('AGD_biale'); c = m.czesc('Czarny_mat')
    x0, x1, y0, y1 = RX1 - 0.31, RX1 - 0.05, RY0 + 0.06, RY0 + 0.45
    b.box(x0, x1, y0, y1, RZ, RZ + 0.025)
    c.box(x0 + 0.02, x1 - 0.02, y0 + 0.01, y1 - 0.01, RZ + 0.025, RZ + 0.075)
    b.box(x0, x1, y0, y1, RZ + 0.075, RZ + 0.10)
    return m


def _tv():
    m = Mebel('Salon_TV', 'salon', na_scianie=True)
    e = m.czesc('Ekran'); c = m.czesc('Czarny_mat')
    w, h, zc = 1.23, 0.71, 1.10
    c.box(TX + 0.036, TX + 0.06, TY - w / 2, TY + w / 2, zc - h / 2, zc + h / 2)
    e.box(TX + 0.06, TX + 0.064, TY - w / 2 + 0.005, TY + w / 2 - 0.005, zc - h / 2 + 0.005, zc + h / 2 - 0.005)
    c.box(TX, TX + 0.036, TY - 0.20, TY + 0.20, zc - 0.15, zc + 0.15)
    return m


def _led_tv():
    m = Mebel('Salon_LED_TV', 'salon', kolizja=False)
    m.czesc('Swiatlo_LED').box(TX + 0.026, TX + 0.036, TY - 0.55, TY + 0.55, 1.40, 1.41)
    return m


def _stolik():
    m = Mebel('Salon_Stolik', 'salon')
    o = m.czesc(OR)
    cx, cy = 7.30, 6.07
    o.cyl(cx, cy, 0.21, 0.50, 0.53, n=40)
    o.cyl(cx, cy, 0.02, 0.03, 0.50)
    o.cyl(cx, cy, 0.16, 0.0, 0.03, n=40)
    return m


def _dywan():
    m = Mebel('Salon_Dywan', 'salon', kolizja=False)
    m.czesc('Welna_kremowa').box(5.80, 7.40, 3.70, 6.00, 0.008, 0.02)
    return m


def _lampa():
    m = Mebel('Salon_Lampa_podlogowa', 'salon')
    o = m.czesc(OR); p = m.czesc('Papier_lampa')
    cx, cy = 5.50, 6.80
    for dx, dy in ((0.14, 0.0), (-0.07, 0.12), (-0.07, -0.12)):
        o.box(cx + dx - 0.012, cx + dx + 0.012, cy + dy - 0.012, cy + dy + 0.012, 0.0, 1.20)
    o.cyl(cx, cy, 0.012, 1.20, 1.30)
    p.cyl(cx, cy, 0.22, 1.25, 1.60, n=40)
    return m


def _lamele():
    m = Mebel('Salon_Lamele', 'salon', kolizja=False, na_scianie=True)
    o = m.czesc(OR); c = m.czesc('Czarny_mat')
    y0, y1 = 4.30, 7.074
    c.box(5.27, 5.275, y0, y1, 0.0, H)
    y = y0 + 0.008
    while y + 0.03 <= y1:
        o.box(5.275, 5.29, y, y + 0.03, 0.0, H); y += 0.045
    return m


def _fotel():
    m = Mebel('Salon_Fotel', 'salon')
    w = m.czesc('Welur_zielony'); o = m.czesc(OR)
    cx, cy = 5.72, 5.95
    for dx, dy in ((-0.25, -0.24), (0.22, -0.24), (-0.25, 0.20), (0.22, 0.20)):
        o.box(cx + dx, cx + dx + 0.04, cy + dy, cy + dy + 0.04, 0.0, 0.10)
    w.cyl(cx, cy, 0.35, 0.10, 0.40, n=40, ry=0.33)
    w.cyl(cx - 0.20, cy, 0.14, 0.40, 0.82, n=32, ry=0.32)
    for dy in (-0.25, 0.25):
        w.cyl(cx + 0.02, cy + dy, 0.24, 0.40, 0.58, n=32, ry=0.08)
    return m


def _plakaty():
    m = Mebel('Salon_Plakaty', 'salon', kolizja=False, na_scianie=True)
    r = m.czesc('Dab_jasny')
    for (y, mat) in ((TY - 0.36, 'Plakat_1'), (TY + 0.36, 'Plakat_2')):
        r.box(7.81, 7.836, y - 0.26, y + 0.26, 1.10, 1.82)
        m.czesc('Zdjecie').box(7.806, 7.81, y - 0.24, y + 0.24, 1.12, 1.80)
        m.czesc(mat).box(7.804, 7.806, y - 0.18, y + 0.18, 1.20, 1.72)
    return m


def obiekty():
    return [_kanapa(), _rtv(), _ps5(), _tv(), _led_tv(), _stolik(), _dywan(), _lampa(), _lamele(), _fotel(), _plakaty()]
