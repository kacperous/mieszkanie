from meble import kuchnia, jadalnia

K = {m.nazwa: m for m in kuchnia.obiekty()}
J = {m.nazwa: m for m in jadalnia.obiekty()}


def test_kuchnia_elementy():
    for n in ('Kuchnia_Lodowka', 'Kuchnia_Zmywarka', 'Kuchnia_Zlew', 'Kuchnia_Plyta', 'Kuchnia_Piekarnik',
              'Kuchnia_Okap', 'Kuchnia_Ekspres'):
        assert n in K, n


def test_plyta_pod_okapem():
    p = K['Kuchnia_Plyta'].bbox(); o = K['Kuchnia_Okap'].bbox()
    assert abs((p[2] + p[3]) / 2 - 1.23) < 0.05 and abs((o[2] + o[3]) / 2 - 1.23) < 0.05
    assert o[4] - p[5] >= 0.55


def test_zlew_przy_podejsciach():
    x0, x1, *_ = K['Kuchnia_Zlew'].bbox()
    assert x0 <= 6.6 and x1 >= 6.9


def test_lodowka_kupiona_wymiar():
    x0, x1, y0, y1, z0, z1 = K['Kuchnia_Lodowka'].bbox()
    assert abs(x1 - x0 - 0.60) < 0.01 and abs(y1 - y0 - 0.65) < 0.01 and abs(z1 - 1.90) < 0.01


def test_zmywarka_60():
    x0, x1, *_ = K['Kuchnia_Zmywarka'].bbox()
    assert abs(x1 - x0 - 0.60) < 0.01


def test_blat_wysokosc():
    for n in ('Kuchnia_Ciag_A_blat', 'Kuchnia_Ciag_B_blat'):
        assert abs(K[n].bbox()[5] - 0.92) < 0.005


def test_stol_rozkladany():
    a = J['Jadalnia_Stol'].bbox(); b = J['Jadalnia_Stol_rozlozony'].bbox()
    assert abs(a[1] - a[0] - 1.20) < 0.01 and abs(a[3] - a[2] - 0.80) < 0.01
    assert abs(b[1] - b[0] - 1.80) < 0.01
    assert not J['Jadalnia_Stol_rozlozony'].kolizja


def test_cztery_krzesla():
    assert len([n for n in J if n.startswith('Jadalnia_Krzeslo')]) == 4


def test_lampa_kula_nad_stolem():
    s = J['Jadalnia_Stol'].bbox(); l = J['Jadalnia_Lampa_kula'].czesci['Papier_lampa'].bbox()
    cx, cy = (l[0] + l[1]) / 2, (l[2] + l[3]) / 2
    assert s[0] < cx < s[1] and s[2] < cy < s[3] and abs(l[1] - l[0] - 0.50) < 0.02


def test_krzeslo_przy_szczycie_stolu():
    k = J['Jadalnia_Krzeslo_4'].bbox()
    assert abs(k[1] - 6.626) < 0.015 and k[0] > 6.05
