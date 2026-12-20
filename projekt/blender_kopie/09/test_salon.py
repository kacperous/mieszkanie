from meble import salon

S = {m.nazwa: m for m in salon.obiekty()}


def test_elementy_salonu():
    for n in ('Salon_Kanapa', 'Salon_TV', 'Salon_PS5', 'Salon_RTV', 'Salon_Stolik', 'Salon_Dywan', 'Salon_Lampa_podlogowa', 'Salon_LED_TV'):
        assert n in S, n


def test_kanapa_wymiar():
    x0, x1, y0, y1, z0, z1 = S['Salon_Kanapa'].bbox()
    assert abs(y1 - y0 - 2.00) < 0.01 and abs(x1 - x0 - 0.90) < 0.01 and x0 >= 5.29


def test_ps5_na_szafce():
    p = S['Salon_PS5'].bbox(); r = S['Salon_RTV'].bbox()
    assert abs(p[4] - r[5]) < 0.002 and r[0] <= p[0] and p[1] <= r[1] and r[2] <= p[2] and p[3] <= r[3]


def test_odleglosc_kanapa_tv():
    k = S['Salon_Kanapa'].bbox(); t = S['Salon_TV'].bbox()
    assert 1.5 <= t[0] - k[1] <= 2.2


def test_tv_55_nad_szafka():
    x0, x1, y0, y1, z0, z1 = S['Salon_TV'].bbox()
    assert abs(y1 - y0 - 1.23) < 0.02 and abs((z0 + z1) / 2 - 1.10) < 0.02 and abs((y0 + y1) / 2 - 5.2) < 0.02
    assert z0 > S['Salon_RTV'].bbox()[5]
