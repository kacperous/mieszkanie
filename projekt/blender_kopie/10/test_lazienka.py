from meble import lazienka
from geom import GRZEJNIKI

L = {m.nazwa: m for m in lazienka.obiekty()}


def test_elementy():
    for n in ('Lazienka_Pralka', 'Lazienka_Suszarka', 'Lazienka_WC', 'Lazienka_Umywalka',
              'Lazienka_Lustro', 'Lazienka_Prysznic_szyba', 'Lazienka_Deszczownica', 'Lazienka_Odplyw'):
        assert n in L, n


def test_slupek_omija_grzejnik():
    g = GRZEJNIKI['lazienka']['bbox']
    for n in ('Lazienka_Pralka', 'Lazienka_Suszarka'):
        assert L[n].bbox()[0] >= g[1] + 0.10


def test_suszarka_nad_pralka():
    p = L['Lazienka_Pralka'].bbox(); s = L['Lazienka_Suszarka'].bbox()
    assert abs(p[0] - s[0]) < 0.005 and 0.0 <= s[4] - p[5] <= 0.03 and s[5] <= 1.80


def test_drzwiczki_pralki_i_suszarki_otwieraja_sie():
    import meble
    x0, x1 = L['Lazienka_Pralka'].bbox()[:2]
    luk = (x0, x1, 0.61, 1.10, 0.0, 1.75)
    for m in meble.wszystkie():
        if m.kolizja and m.nazwa not in ('Lazienka_Pralka', 'Lazienka_Suszarka'):
            b = m.bbox()
            assert not all(b[2 * i] < luk[2 * i + 1] and luk[2 * i] < b[2 * i + 1] for i in range(3)), m.nazwa


def test_odstep_pralka_wc():
    assert L['Lazienka_WC'].bbox()[2] - L['Lazienka_Pralka'].bbox()[3] >= 0.15


def test_wc_na_podejsciu():
    x0, x1, y0, y1, *_ = L['Lazienka_WC'].bbox()
    assert abs((y0 + y1) / 2 - 1.00) < 0.02


def test_prysznic_90():
    x0, x1, y0, y1, z0, z1 = L['Lazienka_Prysznic_szyba'].bbox()
    assert abs(3.088 - y0 - 0.90) < 0.01 and z1 >= 2.0
