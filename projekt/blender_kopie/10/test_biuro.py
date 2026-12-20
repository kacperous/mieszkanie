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


def test_tablica_korkowa_nad_biurkiem_2():
    t = B['Biuro_Tablica_korkowa'].bbox(); b = B['Biuro_Biurko_2'].bbox()
    assert t[4] > b[5] and t[2] >= b[2] - 0.01 and t[3] <= b[3] + 0.01


def test_krzesla_osobno():
    assert 'Biuro_Krzeslo_1' in B and 'Biuro_Krzeslo_2' in B
