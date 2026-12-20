from siatka import Mebel
from meble._pomoc import Uklad, front_shaker, nogi

FR, MO = 'Fronty_biale_shaker', 'Mosiadz'


def _pax():
    m = Mebel('Przedpokoj_Szafa_PAX', 'przedpokoj')
    k = Uklad(m.czesc(FR), '+y'); r = Uklad(m.czesc(MO), '+y')
    x0, x1 = 2.55, 3.55
    k.box(x0, x1, 0.0, 0.58, 0.0, 2.36)
    front_shaker(k, r, x0, (x0 + x1) / 2, 0.02, 2.34, 0.58, 'pionowy_p', ramka=0.07)
    front_shaker(k, r, (x0 + x1) / 2, x1, 0.02, 2.34, 0.58, 'pionowy_l', ramka=0.07)
    return m


def _maskownica():
    m = Mebel('Przedpokoj_Maskownica', 'przedpokoj', na_scianie=True)
    k = Uklad(m.czesc(FR), '+y'); r = Uklad(m.czesc(MO), '+y')
    x0, x1 = 3.57, 4.03
    k.box(x0, x1, 0.0, 0.26, 1.20, 2.36)
    front_shaker(k, r, x0, x1, 1.20, 2.36, 0.26, 'pionowy_ldol', ramka=0.07)
    m.czesc('Dab_jasny').box(x0, x1, 0.0, 0.20, 1.17, 1.20)
    return m


def _szafka_buty():
    m = Mebel('Przedpokoj_Szafka_buty', 'przedpokoj')
    o = m.czesc('Orzech'); r = m.czesc(MO)
    x0, x1, y0, y1 = 3.85, 5.05, 2.078, 2.428
    nogi(o, x0, x1, y0, y1, 0.0, 0.12, g=0.03, wciecie=0.04)
    o.box(x0, x1, y0, y1, 0.12, 0.90)
    w = (x1 - x0) / 3
    for i in range(3):
        a = x0 + i * w
        for j in range(int((w - 0.02) / 0.03)):
            o.box(a + 0.01 + j * 0.03 + 0.004, a + 0.01 + j * 0.03 + 0.026, y0 - 0.012, y0, 0.14, 0.88)
        r.box(a + w / 2 - 0.04, a + w / 2 + 0.04, y0 - 0.03, y0 - 0.018, 0.80, 0.812)
    return m


def _lustro():
    m = Mebel('Przedpokoj_Lustro', 'przedpokoj', na_scianie=True, kolizja=False)
    m.czesc(MO).cyl(4.45, 1.60, 0.36, 2.428 - 0.02, 2.428, n=64, axis='y')
    m.czesc('Stal_nierdzewna').cyl(4.45, 1.60, 0.34, 2.428 - 0.025, 2.428 - 0.02, n=64, axis='y')
    return m


def _wieszak():
    m = Mebel('Przedpokoj_Wieszak', 'przedpokoj', na_scianie=True, kolizja=False)
    o = m.czesc('Orzech'); r = m.czesc(MO); t = m.czesc('Tkanina_bezowa'); z = m.czesc('Tkanina_zielona')
    x = 2.01
    o.box(x, x + 0.025, 2.15, 2.95, 1.62, 1.74)
    for i in range(5):
        y = 2.22 + i * 0.165
        r.cyl(x + 0.025, y, 0.008, 1.66, 1.68, n=8)
        r.box(x + 0.025, x + 0.08, y - 0.007, y + 0.007, 1.66, 1.675)
    t.box(x + 0.03, x + 0.14, 2.20, 2.50, 0.95, 1.66)
    z.box(x + 0.03, x + 0.13, 2.55, 2.80, 1.05, 1.66)
    return m


def _pufa():
    m = Mebel('Przedpokoj_Pufa', 'przedpokoj')
    m.czesc('Juta').cyl(3.40, 2.20, 0.20, 0.0, 0.42, n=32)
    return m


def _chodnik():
    m = Mebel('Przedpokoj_Chodnik', 'przedpokoj', kolizja=False)
    m.czesc('Welna_wzor').box(2.60, 4.80, 0.80, 1.50, 0.008, 0.018)
    return m


def obiekty():
    return [_pax(), _maskownica(), _szafka_buty(), _lustro(), _wieszak(), _pufa(), _chodnik()]
