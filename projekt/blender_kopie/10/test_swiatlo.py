import swiatlo
from geom import SUFIT
from meble import jadalnia


def _dotyka_sufitu(mebel, x, y):
    for m in mebel.czesci.values():
        bb = m.bbox() if m.v else None
        if bb and bb[0] - 0.01 <= x <= bb[1] + 0.01 and bb[2] - 0.01 <= y <= bb[3] + 0.01 and bb[5] >= 2.6:
            return True
    return False


def test_wszystkie_punkty_maja_lampe():
    lampy = swiatlo.obiekty() + [m for m in jadalnia.obiekty() if m.nazwa == 'Jadalnia_Lampa_kula']
    for pokoj, (x, y) in SUFIT.items():
        assert any(_dotyka_sufitu(l, x, y) for l in lampy), pokoj


def test_temperatura_2700():
    assert swiatlo.ZRODLA and all(z['settings']['temperature'] == 2700 and z['settings']['use_temperature'] for z in swiatlo.ZRODLA)


def test_kazda_lampa_ma_zrodlo():
    nazwy = {z['name'] for z in swiatlo.ZRODLA}
    for pokoj in SUFIT:
        assert any(n.lower().startswith(pokoj) for n in nazwy), pokoj


def test_zrodla_w_pomieszczeniach():
    for z in swiatlo.ZRODLA:
        x, y, zz = z['location']
        assert -0.05 <= x <= 7.9 and -0.05 <= y <= 7.1 and 0.0 < zz < 2.64, z['name']
