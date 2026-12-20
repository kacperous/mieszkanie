from meble import przedpokoj

P = {m.nazwa: m for m in przedpokoj.obiekty()}
SKRZYNKA = (3.60, 4.00, 0.0, 0.10, 1.30, 1.90)


def test_elementy():
    for n in ('Przedpokoj_Szafa_PAX', 'Przedpokoj_Maskownica', 'Przedpokoj_Szafka_buty', 'Przedpokoj_Lustro',
              'Przedpokoj_Wieszak', 'Przedpokoj_Pufa', 'Przedpokoj_Chodnik'):
        assert n in P, n


def test_skrzynka_zakryta():
    m = P['Przedpokoj_Maskownica'].bbox()
    assert all(m[2 * i] <= SKRZYNKA[2 * i] and SKRZYNKA[2 * i + 1] <= m[2 * i + 1] for i in range(3))


def test_wlacznik_przy_wejsciu_wolny():
    assert P['Przedpokoj_Maskownica'].bbox()[4] > 1.15


def test_szafa_pax_100():
    x0, x1, y0, y1, z0, z1 = P['Przedpokoj_Szafa_PAX'].bbox()
    assert abs(x1 - x0 - 1.00) < 0.01 and y1 <= 0.645 and abs(z1 - 2.36) < 0.01
