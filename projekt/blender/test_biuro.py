from meble import biuro

B = {m.nazwa: m for m in biuro.obiekty()}


def test_dwa_biurka_120x70():
    for n in ('Biuro_Biurko_1', 'Biuro_Biurko_2'):
        x0, x1, y0, y1, z0, z1 = B[n].bbox()
        assert sorted((round(x1 - x0, 2), round(y1 - y0, 2))) == [0.70, 1.20] and abs(z1 - 0.75) < 0.005


def test_mapa_na_scianie_wsch():
    x0, x1, y0, y1, z0, z1 = B['Biuro_Mapa_swiata'].bbox()
    assert x1 <= 5.149 + 1e-6 and x0 >= 5.08 and abs(y1 - y0 - 1.50) < 0.05 and z0 >= 0.95
    assert len(B['Biuro_Mapa_swiata'].czesci['Pinezka'].v) // 32 >= 12


def test_biurka_obok_siebie_przy_scianie_zach():
    a = B['Biuro_Biurko_2'].bbox(); b = B['Biuro_Biurko_1'].bbox()
    assert abs(a[0] - 3.192) < 1e-6 and abs(b[0] - 3.192) < 1e-6 and abs(a[3] - b[2]) < 1e-6
    assert a[2] >= 3.509 + 0.3 and b[3] <= 6.47


def test_krzesla_przy_biurkach_poza_drzwiami():
    for k, d in (('Biuro_Krzeslo_2', 'Biuro_Biurko_2'), ('Biuro_Krzeslo_1', 'Biuro_Biurko_1')):
        x0, x1, y0, y1, _, _ = B[k].bbox(); b = B[d].bbox()
        assert y0 >= b[2] and y1 <= b[3] and y0 >= 4.244 and x1 <= 5.149 - 0.4


def test_tablica_korkowa_nad_biurkami():
    t = B['Biuro_Tablica_korkowa'].bbox(); a = B['Biuro_Biurko_2'].bbox(); b = B['Biuro_Biurko_1'].bbox()
    assert t[4] > a[5] and t[2] >= a[2] and t[3] <= b[3]


def test_krzesla_osobno():
    assert 'Biuro_Krzeslo_1' in B and 'Biuro_Krzeslo_2' in B


def test_szafa_pelna_we_wnece():
    from geom import H
    assert 'Biuro_Regal_wneka' not in B
    x0, x1, y0, y1, z0, z1 = B['Biuro_Szafa_wneka'].bbox()
    assert x0 >= 4.18 and x1 <= 5.149 and x1 - x0 >= 0.94 and y0 >= 2.548 and y1 <= 3.209 + 0.002 and abs(z1 - H) < 0.002


def test_regal_na_cala_sciane():
    from geom import H
    assert 'Biuro_Regal_nisza' not in B
    x0, x1, y0, y1, z0, z1 = B['Biuro_Regal'].bbox()
    assert abs(x0 - 3.192) < 0.002 and abs(x1 - 4.18) < 0.002 and abs(y0 - 3.209) < 0.002 and y1 - y0 <= 0.32 and abs(z1 - H) < 0.002
    assert y1 < B['Biuro_Biurko_2'].bbox()[2] - 0.4
