from meble import lazienka
from geom import GRZEJNIKI

L = {m.nazwa: m for m in lazienka.obiekty()}


def test_elementy():
    for n in ('Lazienka_Pralka', 'Lazienka_Suszarka', 'Lazienka_Blat', 'Lazienka_WC', 'Lazienka_Umywalka',
              'Lazienka_Lustro', 'Lazienka_Prysznic_szyba', 'Lazienka_Deszczownica', 'Lazienka_Odplyw'):
        assert n in L, n


def test_blat_pod_drabinka():
    assert L['Lazienka_Blat'].bbox()[5] <= GRZEJNIKI['lazienka']['bbox'][4] - 0.15


def test_pralka_przy_podejsciach():
    x0, x1, y0, y1, z0, z1 = L['Lazienka_Pralka'].bbox()
    assert x0 <= 0.6 <= x1 and y0 < 0.02 and abs(z1 - 0.85) < 0.005


def test_suszarka_obok_pralki():
    p = L['Lazienka_Pralka'].bbox(); s = L['Lazienka_Suszarka'].bbox()
    assert 0 <= s[0] - p[1] <= 0.01 and abs(s[5] - 0.85) < 0.005


def test_odstep_pralka_wc():
    assert L['Lazienka_WC'].bbox()[2] - L['Lazienka_Pralka'].bbox()[3] >= 0.15


def test_wc_na_podejsciu():
    x0, x1, y0, y1, *_ = L['Lazienka_WC'].bbox()
    assert abs((y0 + y1) / 2 - 1.00) < 0.02


def test_prysznic_90():
    x0, x1, y0, y1, z0, z1 = L['Lazienka_Prysznic_szyba'].bbox()
    assert abs(3.088 - y0 - 0.90) < 0.01 and z1 >= 2.0
