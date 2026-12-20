from meble import salon

S = {m.nazwa: m for m in salon.obiekty()}


def test_elementy_salonu():
    for n in ('Salon_Kanapa', 'Salon_TV', 'Salon_PS5', 'Salon_RTV', 'Salon_Stolik', 'Salon_Dywan', 'Salon_Lampa_podlogowa', 'Salon_LED_TV'):
        assert n in S, n


def test_kanapa_wymiar():
    x0, x1, y0, y1, z0, z1 = S['Salon_Kanapa'].bbox()
    assert abs(y1 - y0 - 2.00) < 0.01 and abs(x1 - x0 - 0.90) < 0.01 and x1 <= 7.836 and x0 > 6.8


def test_ps5_na_szafce():
    p = S['Salon_PS5'].bbox(); r = S['Salon_RTV'].bbox()
    assert abs(p[4] - r[5]) < 0.002 and r[0] <= p[0] and p[1] <= r[1] and r[2] <= p[2] and p[3] <= r[3]


def test_odleglosc_kanapa_tv():
    k = S['Salon_Kanapa'].bbox(); t = S['Salon_TV'].bbox()
    assert 1.5 <= k[0] - t[1] <= 2.2


def test_tv_55_nad_szafka():
    x0, x1, y0, y1, z0, z1 = S['Salon_TV'].bbox()
    assert abs(y1 - y0 - 1.23) < 0.02 and abs((z0 + z1) / 2 - 1.10) < 0.02 and x0 >= 5.29 and x1 < 5.40
    assert z0 > S['Salon_RTV'].bbox()[5]


def test_tv_przy_gniazdku_sciana_zach():
    from geom import GNIAZDKA
    x, y, z = GNIAZDKA['salon_sciana_zach']
    r = S['Salon_RTV'].bbox()
    assert r[2] <= y <= r[3] and S['Salon_RTV'].otwor_na_gniazdko


def test_kanapa_srodek_naprzeciw_tv():
    k = S['Salon_Kanapa'].bbox(); t = S['Salon_TV'].bbox()
    assert abs((k[2] + k[3]) / 2 - (t[2] + t[3]) / 2) < 0.05


def test_styl_mid_century():
    from geom import H
    l = S['Salon_Lamele'].bbox()
    assert l[0] >= 5.27 - 1e-6 and l[1] <= 5.29 + 1e-6 and l[2] >= 4.244 and abs(l[5] - H) < 0.002
    assert 'Boucle_kremowy' in S['Salon_Kanapa'].czesci and 'Welur_zielony' in S['Salon_Fotel'].czesci
    f = S['Salon_Fotel'].bbox()
    assert f[2] > S['Salon_RTV'].bbox()[3] and f[3] < 6.58
    assert {'Plakat_1', 'Plakat_2'} <= set(S['Salon_Plakaty'].czesci)
