from siatka import Mebel
from meble._pomoc import nogi

LEN, OR = 'Len_owsiany', 'Orzech'
KX0, KX1, KY0, KY1 = 5.31, 6.21, 4.25, 6.25
RX0, RX1, RY0, RY1, RZ = 7.406, 7.826, 4.60, 5.80, 0.45
TY = 5.20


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
    return m


def _rtv():
    m = Mebel('Salon_RTV', 'salon')
    o = m.czesc(OR); r = m.czesc('Mosiadz'); c = m.czesc('Czarny_mat')
    nogi(o, RX0, RX1, RY0, RY1, 0.0, 0.12, g=0.03, wciecie=0.04)
    o.box(RX0, RX1, RY0, RY1, 0.12, RZ)
    for i in range(int((RY1 - RY0 - 0.40) / 0.03)):
        y = RY0 + 0.40 + i * 0.03
        o.box(RX0 - 0.012, RX0, y + 0.004, y + 0.026, 0.14, RZ - 0.02)
    c.box(RX0 - 0.001, RX0 + 0.30, RY0 + 0.02, RY0 + 0.38, 0.14, RZ - 0.02)
    r.box(RX0 - 0.02, RX0 - 0.01, RY0 + 0.80, RY0 + 0.81, 0.24, 0.34)
    for y in (RY0 + 0.08, RY0 + 0.24):
        c.box(RX0 + 0.05, RX0 + 0.20, y, y + 0.10, 0.14, 0.19)
    return m


def _ps5():
    m = Mebel('Salon_PS5', 'salon', kolizja=False)
    b = m.czesc('AGD_biale'); c = m.czesc('Czarny_mat')
    x0, x1, y0, y1 = RX0 + 0.05, RX0 + 0.31, RY1 - 0.45, RY1 - 0.06
    b.box(x0, x1, y0, y1, RZ, RZ + 0.025)
    c.box(x0 + 0.02, x1 - 0.02, y0 + 0.01, y1 - 0.01, RZ + 0.025, RZ + 0.075)
    b.box(x0, x1, y0, y1, RZ + 0.075, RZ + 0.10)
    return m


def _tv():
    m = Mebel('Salon_TV', 'salon', na_scianie=True)
    e = m.czesc('Ekran'); c = m.czesc('Czarny_mat')
    w, h, zc = 1.23, 0.71, 1.10
    c.box(7.776, 7.80, TY - w / 2, TY + w / 2, zc - h / 2, zc + h / 2)
    e.box(7.772, 7.776, TY - w / 2 + 0.005, TY + w / 2 - 0.005, zc - h / 2 + 0.005, zc + h / 2 - 0.005)
    c.box(7.80, 7.836, TY - 0.20, TY + 0.20, zc - 0.15, zc + 0.15)
    return m


def _led_tv():
    m = Mebel('Salon_LED_TV', 'salon', kolizja=False)
    l = m.czesc('Swiatlo_LED')
    l.box(7.80, 7.81, TY - 0.55, TY + 0.55, 1.40, 1.41)
    return m


def _stolik():
    m = Mebel('Salon_Stolik', 'salon')
    o = m.czesc(OR)
    cx, cy = 6.80, 5.25
    o.cyl(cx, cy, 0.25, 0.40, 0.43, n=40, ry=0.45)
    o.cyl(cx, cy, 0.20, 0.08, 0.10, n=40, ry=0.38)
    for dx, dy in ((-0.13, -0.30), (0.13, -0.30), (-0.13, 0.30), (0.13, 0.30)):
        o.cyl(cx + dx, cy + dy, 0.02, 0.0, 0.40)
    return m


def _dywan():
    m = Mebel('Salon_Dywan', 'salon', kolizja=False)
    m.czesc('Welna_kremowa').box(5.80, 7.40, 4.10, 6.40, 0.008, 0.02)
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
