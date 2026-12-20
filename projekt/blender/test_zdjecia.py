import geom
import zdjecia

POKOJE = ['przedpokoj', 'kuchnia', 'salon', 'biuro', 'sypialnia', 'lazienka']


def test_kazdy_pokoj_ma_trzy_ujecia():
    for p in POKOJE:
        assert len([u for u in zdjecia.UJECIA if u['pokoj'] == p]) >= 3, p


def test_nowe_kamery_w_swoim_pokoju():
    strefa = dict(kuchnia=('salon',))
    for n, k in zdjecia.NOWE_KAMERY.items():
        x, y, _ = k['location']
        pokoj = next(u['pokoj'] for u in zdjecia.UJECIA if u['kamera'] == n)
        assert any(geom.w_pokoju(p, x, y) for p in strefa.get(pokoj, (pokoj,))), n


def test_nazwy_plikow_unikalne():
    sciezki = [zdjecia.sciezka(u, pora) for u in zdjecia.UJECIA for pora in u['pory']]
    assert len(sciezki) == len(set(sciezki))
