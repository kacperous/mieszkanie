from siatka import Mebel
from meble._pomoc import nogi

LEN, OR = 'Len_owsiany', 'Orzech'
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


def obiekty():
    return [_kanapa(), _rtv(), _ps5(), _tv(), _led_tv(), _stolik(), _dywan(), _lampa()]
