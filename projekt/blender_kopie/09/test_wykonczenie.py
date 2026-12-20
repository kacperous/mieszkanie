from geom import pole
import wykonczenie


def test_prostokaty_rozlaczne_i_pelne():
    for p in ('przedpokoj', 'salon', 'sypialnia', 'biuro', 'lazienka'):
        r = wykonczenie.prostokaty(p)
        assert abs(sum((x1 - x0) * (y1 - y0) for x0, x1, y0, y1 in r) - pole(p)) < 1e-6
        for i in range(len(r)):
            for j in range(i + 1, len(r)):
                a, b = r[i], r[j]
                assert not (a[0] < b[1] - 1e-9 and b[0] < a[1] - 1e-9 and a[2] < b[3] - 1e-9 and b[2] < a[3] - 1e-9)


def test_jodelka_pokrywa_podloge():
    ob = {o.nazwa: o for o in wykonczenie.obiekty()}
    m = ob['Podloga_jodelka'].czesci['Panel_jodelka_dab']
    pola = 0.0
    for i in range(0, len(m.v), 8):
        xs = [p[0] for p in m.v[i:i + 8]]; ys = [p[1] for p in m.v[i:i + 8]]
        pola += (max(xs) - min(xs)) * (max(ys) - min(ys))
    oczekiwane = sum(pole(p) for p in ('przedpokoj', 'salon', 'sypialnia', 'biuro'))
    assert abs(pola - oczekiwane) < 0.2


def test_cegla_sciana_zach_salonu():
    ob = {o.nazwa: o for o in wykonczenie.obiekty()}
    x0, x1, y0, y1, z0, z1 = ob['Salon_Cegla'].bbox()
    assert abs(x0 - 5.27) < 0.005 and abs(x1 - 5.29) < 0.005 and y0 <= 2.44 and y1 >= 7.06


def test_cegla_omija_drzwi_biura():
    ob = {o.nazwa: o for o in wykonczenie.obiekty()}
    m = ob['Salon_Cegla'].czesci['Cegla_biala']
    for i in range(0, len(m.v), 8):
        ys = [p[1] for p in m.v[i:i + 8]]; zs = [p[2] for p in m.v[i:i + 8]]
        if min(zs) < 2.07:
            assert max(ys) <= 3.457 + 1e-6 or min(ys) >= 4.244 - 1e-6


def test_wykonczenie_bez_kolizji():
    assert all(not o.kolizja for o in wykonczenie.obiekty())


def test_brak_listwy_w_otwartym_przejsciu_przedpokoj_salon():
    ob = {o.nazwa: o for o in wykonczenie.obiekty()}
    m = ob['Listwy_przypodlogowe'].czesci['Listwa_biala']
    for i in range(0, len(m.v), 8):
        xs = [p[0] for p in m.v[i:i + 8]]; ys = [p[1] for p in m.v[i:i + 8]]
        if min(xs) > 5.25 and max(xs) < 5.29:
            assert min(ys) >= 2.40, (xs, ys)
