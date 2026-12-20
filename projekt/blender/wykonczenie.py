from geom import POKOJE, H, HD, w_pokoju
from siatka import M, Mebel

GRUBOSC_PODLOGI = 0.008
LISTWA_H = 0.08
LISTWA_T = 0.012
OTWORY = [
    ('y', 0.0, 4.039, 5.048),
    ('x', 1.909, 1.177, 2.045), ('x', 2.010, 1.177, 2.045),
    ('y', 3.088, 2.142, 2.950), ('y', 3.209, 2.142, 2.950),
    ('x', 5.149, 3.457, 4.244), ('x', 5.270, 3.457, 4.244),
    ('y', 7.074, 1.618, 2.596), ('y', 7.074, 6.057, 7.560),
    ('x', 5.270, 0.0, 2.428),
]


def _siatka(pokoj):
    xs = sorted({v for r in POKOJE[pokoj] for v in r[1:3]})
    ys = sorted({v for r in POKOJE[pokoj] for v in r[3:5]})
    return xs, ys


def prostokaty(pokoj):
    xs, ys = _siatka(pokoj)
    out = []
    for j in range(len(ys) - 1):
        biezacy = None
        for i in range(len(xs) - 1):
            if w_pokoju(pokoj, (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2):
                biezacy = [biezacy[0], xs[i + 1], ys[j], ys[j + 1]] if biezacy else [xs[i], xs[i + 1], ys[j], ys[j + 1]]
            elif biezacy:
                out.append(tuple(biezacy)); biezacy = None
        if biezacy:
            out.append(tuple(biezacy))
    return out


def _odejmij(od, do, dziury):
    odc = [(od, do)]
    for a, b in dziury:
        nowe = []
        for c, d in odc:
            if b <= c or a >= d:
                nowe.append((c, d))
            else:
                if a > c:
                    nowe.append((c, a))
                if b < d:
                    nowe.append((b, d))
        odc = nowe
    return [(c, d) for c, d in odc if d - c > 0.02]


def krawedzie(pokoj):
    xs, ys = _siatka(pokoj)
    jest = lambda x, y: w_pokoju(pokoj, x, y)
    e = 1e-4
    out = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if not jest(cx, cy):
                continue
            for os_, linia, od, do, kier, sasiad in (
                    ('y', ys[j], xs[i], xs[i + 1], +1, (cx, ys[j] - e)),
                    ('y', ys[j + 1], xs[i], xs[i + 1], -1, (cx, ys[j + 1] + e)),
                    ('x', xs[i], ys[j], ys[j + 1], +1, (xs[i] - e, cy)),
                    ('x', xs[i + 1], ys[j], ys[j + 1], -1, (xs[i + 1] + e, cy))):
                if not jest(*sasiad):
                    dz = [(a, b) for o, l, a, b in OTWORY if o == os_ and abs(l - linia) < 1e-3]
                    out += [(os_, linia, a, b, kier) for a, b in _odejmij(od, do, dz)]
    return out


def _podloga(pokoje, material, nazwa):
    ob = Mebel(nazwa, pokoje[0], kolizja=False)
    m = ob.czesc(material)
    for p in pokoje:
        for x0, x1, y0, y1 in prostokaty(p):
            m.box(x0, x1, y0, y1, 0.0, GRUBOSC_PODLOGI)
    return ob


def _podloga_lazienka():
    ob = _podloga(['lazienka'], 'Trawertyn_podloga', 'Lazienka_podloga')
    f = ob.czesc('Fuga'); z = GRUBOSC_PODLOGI
    for x0, x1, y0, y1 in prostokaty('lazienka'):
        x = x0 + 0.60
        while x < x1 - 0.01:
            f.box(x - 0.001, x + 0.001, y0, y1, z, z + 0.0005); x += 0.60
        y = y0 + 1.20
        while y < y1 - 0.01:
            f.box(x0, x1, y - 0.001, y + 0.001, z, z + 0.0005); y += 1.20
    return ob


def _listwy():
    ob = Mebel('Listwy_przypodlogowe', 'salon', kolizja=False)
    m = ob.czesc('Listwa_biala')
    z0, z1 = GRUBOSC_PODLOGI, GRUBOSC_PODLOGI + LISTWA_H
    for p in ('przedpokoj', 'salon', 'sypialnia', 'biuro'):
        for os_, linia, a, b, kier in krawedzie(p):
            t0, t1 = sorted((linia, linia + kier * LISTWA_T))
            if os_ == 'y':
                m.box(a, b, t0, t1, z0, z1)
            else:
                m.box(t0, t1, a, b, z0, z1)
    return ob


def obiekty():
    return [_podloga(['przedpokoj', 'salon', 'sypialnia', 'biuro'], 'Panel_jodelka_dab', 'Podloga_jodelka'),
            _podloga_lazienka(),
            _listwy()]
