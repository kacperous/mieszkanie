from meble import przedpokoj

P = {m.nazwa: m for m in przedpokoj.obiekty()}
SKRZYNKA = (3.60, 4.00, 0.0, 0.10, 1.30, 1.90)


def test_elementy():
    assert 'Przedpokoj_Maskownica' not in P
    for n in ('Przedpokoj_Szafa_PAX', 'Przedpokoj_Siedzisko', 'Przedpokoj_Szafka_buty', 'Przedpokoj_Lustro',
              'Przedpokoj_Wieszak', 'Przedpokoj_Chodnik'):
        assert n in P, n


def test_siedzisko_przy_drzwiach():
    x0, x1, y0, y1, z0, z1 = P['Przedpokoj_Siedzisko'].bbox()
    assert x0 >= 3.55 and x1 <= 4.039 and y0 >= 0.0 and y1 <= 0.40 and 0.44 <= z1 <= 0.52
    assert z1 < SKRZYNKA[4]


def test_szafa_pax_100():
    x0, x1, y0, y1, z0, z1 = P['Przedpokoj_Szafa_PAX'].bbox()
    assert abs(x1 - x0 - 1.00) < 0.01 and y1 <= 0.645 and abs(z1 - 2.36) < 0.01
