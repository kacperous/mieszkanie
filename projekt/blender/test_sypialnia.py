from meble import sypialnia

S = {m.nazwa: m for m in sypialnia.obiekty()}


def test_elementy():
    for n in ('Sypialnia_Lozko', 'Sypialnia_Szafa_PAX', 'Sypialnia_Szafka_nocna_1', 'Sypialnia_Szafka_nocna_2',
              'Sypialnia_Polka', 'Sypialnia_Rzutnik', 'Sypialnia_Kinkiet_1', 'Sypialnia_Kinkiet_2', 'Sypialnia_Dywan', 'Sypialnia_Zaslony'):
        assert n in S, n


def test_lozko_160x200():
    x0, x1, y0, y1, *_ = S['Sypialnia_Lozko'].czesci['Materac_bialy'].bbox()
    assert abs(x1 - x0 - 2.00) < 0.01 and abs(y1 - y0 - 1.60) < 0.01


def test_rzutnik_na_polce():
    p = S['Sypialnia_Polka'].bbox(); r = S['Sypialnia_Rzutnik'].bbox()
    assert abs(r[4] - p[5]) < 0.002 and p[2] <= r[2] and r[3] <= p[3] and p[5] >= 1.55
    assert list(S['Sypialnia_Polka'].czesci) == ['Orzech']


def test_szafa_przesuwna_bez_skrzydel():
    x0, x1, y0, y1, z0, z1 = S['Sypialnia_Szafa_PAX'].bbox()
    assert abs(x1 - x0 - 2.00) < 0.01 and y1 - y0 <= 0.70 and abs(z1 - 2.36) < 0.01
    assert S['Sypialnia_Lozko'].bbox()[2] - y1 >= 0.55
