import math
import geom
import tour
from meble import wszystkie


def test_kazda_klatka_kamery_w_pokoju_i_poza_meblami():
    wysokie = [m for m in wszystkie() if m.bbox()[5] > tour.OKO - 0.2 and m.bbox()[4] < tour.OKO + 0.2 and 'Plytki' not in m.nazwa]
    zle = []
    for f, (poz, _, _) in enumerate(tour.klatki()):
        x, y, z = poz
        if not any(geom.w_pokoju(p, x, y) for p in geom.POKOJE):
            zle.append((f, 'poza', round(x, 2), round(y, 2)))
        for m in wysokie:
            b = m.bbox()
            if b[0] - 0.15 < x < b[1] + 0.15 and b[2] - 0.15 < y < b[3] + 0.15:
                zle.append((f, m.nazwa))
    assert zle == []


def test_dlugosc_i_plynnosc():
    k = tour.klatki()
    assert len(k) == tour.FPS * 30
    ciecia = 0
    for a, b in zip(k, k[1:]):
        if math.dist(a[0], b[0]) > 0.3:
            ciecia += 1
        else:
            assert math.dist(a[0], b[0]) < 0.05
    assert ciecia == len(tour.UJECIA) - 1


def test_rotacja_ciagla_w_ujeciu():
    k = tour.klatki()
    for a, b in zip(k, k[1:]):
        if math.dist(a[0], b[0]) < 0.3:
            assert abs(a[1][2] - b[1][2]) < 0.05
