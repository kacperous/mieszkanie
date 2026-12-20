H = 2.64
HD = 2.08
HW = 2.28
G = {'xLo': -0.219, 'xLbath': 0.161, 'xBO1': 3.071, 'xBO2': 3.192, 'xOL1': 5.149, 'xOL2': 5.27, 'xR': 7.836,
     'yN': 7.074, 'yNo': 7.453, 'yBB1': 3.209, 'yBB2': 3.088, 'yOB': 2.548, 'yOBo': 2.428, 'xBH': 1.909, 'xBH2': 2.01,
     'shx1': 3.757, 'shx2': 4.18, 'pilx': 4.503, 'pily': 6.908, 'hsx': 2.546, 'hsy': 0.632, 'ksx': 7.046, 'ksy': 0.632}
DRZWI = {
    'wejscie': dict(os='x', od=4.039, do=5.048, sciana=0.0, w_strone=+1, szer=0.90),
    'lazienka': dict(os='y', od=1.177, do=2.045, sciana=1.909, w_strone=-1, szer=0.80),
    'sypialnia': dict(os='x', od=2.142, do=2.950, sciana=3.209, w_strone=+1, szer=0.80),
    'biuro': dict(os='y', od=3.457, do=4.244, sciana=5.149, w_strone=-1, szer=0.80),
}
OKNA = {
    'sypialnia_balkon': dict(x0=1.618, x1=2.596, z0=0.0, z1=HW),
    'biuro_okno': dict(x0=3.293, x1=4.080, z0=0.66, z1=HW),
    'salon_balkon': dict(x0=6.057, x1=7.560, z0=0.0, z1=HW),
}
GRZEJNIKI = {
    'sypialnia': dict(bbox=(0.70, 1.40, 6.91, 7.074, 0.0, 0.73), front='-y'),
    'biuro': dict(bbox=(3.192, 3.35, 6.47, 6.87, 0.0, 0.73), front='+x'),
    'salon': dict(bbox=(7.68, 7.836, 5.92, 6.92, 0.0, 0.73), front='-x'),
    'lazienka': dict(bbox=(0.24, 0.74, 0.0, 0.09, 1.08, 2.35), front='+y'),
}
GNIAZDKA = {
    'sypialnia_lozko': (0.0, 4.40, 0.30), 'salon_sciana_zach': (5.27, 5.40, 0.30), 'salon_wlacznik': (5.27, 3.00, 1.10),
    'kuchnia_blat': (7.836, 2.14, 1.15), 'kuchnia_okap': (7.836, 1.23, 2.18), 'kuchnia_zlew1': (6.85, 0.0, 0.55),
    'kuchnia_zlew2': (6.60, 0.0, 0.40), 'przedpokoj_wejscie': (3.839, 0.0, 1.10),
}
SUFIT = {'sypialnia': (1.54, 5.14), 'biuro': (4.17, 5.60), 'salon': (6.55, 5.90), 'jadalnia': (6.55, 3.60),
         'kuchnia': (6.20, 1.60), 'przedpokoj': (3.20, 1.50), 'lazienka': (1.03, 1.55)}
POKOJE = {
    'przedpokoj': [(+1, 2.010, 5.270, 0.0, 3.088), (-1, 2.010, 2.546, 0.0, 0.632), (-1, 3.757, 5.270, 2.428, 3.088)],
    'salon': [(+1, 5.270, 7.836, 0.0, 7.074), (-1, 7.046, 7.836, 0.0, 0.632)],
    'sypialnia': [(+1, 0.0, 3.071, 3.209, 7.074)],
    'biuro': [(+1, 3.192, 5.149, 3.209, 7.074), (+1, 4.180, 5.149, 2.548, 3.209), (-1, 4.503, 5.149, 6.908, 7.074)],
    'lazienka': [(+1, 0.161, 1.909, 0.0, 3.088)],
}


def pole(pokoj):
    return sum(s * (x1 - x0) * (y1 - y0) for s, x0, x1, y0, y1 in POKOJE[pokoj])


def w_pokoju(pokoj, x, y):
    w = 0
    for s, x0, x1, y0, y1 in POKOJE[pokoj]:
        if x0 - 1e-6 <= x <= x1 + 1e-6 and y0 - 1e-6 <= y <= y1 + 1e-6:
            w += s
    return w > 0
