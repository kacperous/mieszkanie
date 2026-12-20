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


def test_blat_barowy_zamiast_stolu():
    x0, x1, y0, y1, z0, z1 = J['Jadalnia_Blat_barowy'].bbox()
    assert abs(x1 - 7.836) < 0.01 and x0 >= 6.20 and abs(y0 - 2.632) < 0.005 and abs(z1 - 0.92) < 0.005
    assert 'Jadalnia_Stol' not in J


def test_hokery_pod_nawisem():
    h = [m for n, m in J.items() if n.startswith('Jadalnia_Hoker')]
    assert len(h) == 2
    b = J['Jadalnia_Blat_barowy'].bbox()
    for m in h:
        x0, x1, y0, y1, z0, z1 = m.bbox()
        assert y0 >= b[3] - 0.25 and b[0] <= x0 and x1 <= b[1] and z1 < b[5]


def test_przejscie_przedpokoj_salon_obok_blatu():
    assert J['Jadalnia_Blat_barowy'].bbox()[0] - 5.27 >= 0.90


def test_lampa_kula_nad_blatem():
    b = J['Jadalnia_Blat_barowy'].bbox(); l = J['Jadalnia_Lampa_kula'].czesci['Papier_lampa'].bbox()
    cx, cy = (l[0] + l[1]) / 2, (l[2] + l[3]) / 2
    assert b[0] < cx < b[1] and b[2] < cy < b[3] and l[4] - b[5] >= 0.55


def test_polki_otwarte_bez_widocznych_wspornikow():
    from meble import kuchnia
    p = next(m for m in kuchnia.obiekty() if m.nazwa == 'Kuchnia_Polki_otwarte')
    assert list(p.czesci) == ['Orzech']
    z = sorted({round(v[2], 3) for v in p.czesci['Orzech'].v})
    assert len(z) == 4 and all(round(z[i + 1] - z[i], 3) == 0.04 for i in (0, 2))


def test_zabudowa_do_sufitu():
    from meble import kuchnia
    from geom import H
    K = {m.nazwa: m for m in kuchnia.obiekty()}
    for n in [n for n in K if n.startswith('Kuchnia_Gorna')] + ['Kuchnia_Panel_boczny']:
        assert abs(K[n].bbox()[5] - H) < 0.002, n
    g = K['Kuchnia_Gorna_nad_lodowka'].bbox(); l = K['Kuchnia_Lodowka'].bbox()
    assert g[4] - l[5] <= 0.03 and g[3] >= l[3] and K['Kuchnia_Panel_boczny'].bbox()[3] >= l[3]


def test_kuchnia_orzech_i_zielone_kafle():
    from meble import kuchnia
    K = {m.nazwa: m for m in kuchnia.obiekty()}
    assert 'Orzech' in K['Kuchnia_Gorna_A'].czesci and 'Fronty_biale_shaker' not in K['Kuchnia_Gorna_A'].czesci
    assert set(K['Kuchnia_Plytki_A'].czesci) == {'Plytka_zielona', 'Fuga_jasna'}
