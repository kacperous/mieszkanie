import pytest
from siatka import Mebel
import kolizje
from meble import wszystkie


def mebel(nazwa, pokoj, bb, **kw):
    m = Mebel(nazwa, pokoj, **kw)
    m.czesc('x').box(*bb)
    return m


ZLE = {
    'drzwi': mebel('Zly', 'przedpokoj', (4.2, 4.8, 0.1, 0.5, 0, 1)),
    'grzejnik': mebel('Zly', 'salon', (7.5, 7.65, 6.0, 6.5, 0, 0.5)),
    'gniazdko': mebel('Zly', 'sypialnia', (0.0, 0.5, 4.2, 4.6, 0, 0.6)),
    'przejscie': mebel('Zly', 'salon', (5.4, 5.8, 2.0, 2.4, 0, 0.8)),
    'poza': mebel('Zly', 'sypialnia', (2.8, 3.3, 4.0, 4.5, 0, 0.5)),
}


@pytest.mark.parametrize('rodzaj,funkcja', [('drzwi', kolizje.skrzydla), ('grzejnik', kolizje.grzejniki),
                                            ('gniazdko', kolizje.gniazdka), ('przejscie', kolizje.przejscia),
                                            ('poza', kolizje.obrys)])
def test_detektor_wykrywa(rodzaj, funkcja):
    assert funkcja([ZLE[rodzaj]])


def test_obrys_cienkich_przy_scianie():
    assert kolizje.obrys([mebel('Cienki', 'salon', (6.0, 7.0, 0.0, 0.008, 1, 1.4))]) == []


def test_detektor_nakladania():
    a = mebel('A', 'salon', (6, 7, 3, 4, 0, 1)); b = mebel('B', 'salon', (6.5, 7.5, 3.5, 4.5, 0.5, 1.5))
    assert kolizje.nakladanie([a, b])


import dekoracje
MEBLE = wszystkie() + dekoracje.obiekty()


def test_skrzydla_drzwi_wolne():
    assert kolizje.skrzydla(MEBLE) == []


def test_grzejniki_odsloniete():
    assert kolizje.grzejniki(MEBLE) == []


def test_gniazdka_dostepne():
    assert kolizje.gniazdka(MEBLE) == []


def test_przejscia():
    assert kolizje.przejscia(MEBLE) == []


def test_brak_nakladania():
    assert kolizje.nakladanie(MEBLE) == []


def test_w_obrysie_pokoju():
    assert kolizje.obrys(MEBLE) == []
