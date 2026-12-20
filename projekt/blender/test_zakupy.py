import json
import os
import subprocess
import pytest

ANTYBOT = ('mediaexpert.pl', 'euro.com.pl', 'leroymerlin.pl')
Z = json.load(open(os.path.join(os.path.dirname(__file__), 'zakupy.json')))
WYMAGANE = ['Kuchnia_Plyta', 'Kuchnia_Piekarnik', 'Kuchnia_Okap', 'Kuchnia_Ekspres', 'Kuchnia_Zlew', 'Jadalnia_Hoker_1',
            'Salon_Kanapa', 'Salon_RTV', 'Salon_Dywan', 'Sypialnia_Lozko', 'Sypialnia_Szafa_PAX', 'Sypialnia_Szafka_nocna_1',
            'Biuro_Biurko_1', 'Biuro_Krzeslo_1', 'Biuro_Mapa_swiata', 'Biuro_Tablica_korkowa', 'Biuro_Szafa_wneka', 'Biuro_Regal', 'Lazienka_WC', 'Lazienka_Umywalka',
            'Lazienka_Prysznic_szyba', 'Lazienka_Deszczownica', 'Przedpokoj_Szafa_PAX', 'Przedpokoj_Siedzisko',
            'Przedpokoj_Szafka_buty', 'Przedpokoj_Lustro', 'Kuchnia_Lodowka', 'Kuchnia_Zmywarka', 'Lazienka_Pralka', 'Lazienka_Suszarka']


def test_kazdy_mebel_ma_pozycje():
    from meble import wszystkie
    obecne = {m for p in Z for m in p['meble']}
    assert [w for w in WYMAGANE if w not in obecne] == []
    assert [m.nazwa for m in wszystkie() if m.nazwa not in obecne] == []


def test_kupione_oznaczone():
    kupione = {m for p in Z if p['status'] == 'kupione' for m in p['meble']}
    assert {'Kuchnia_Lodowka', 'Kuchnia_Zmywarka', 'Lazienka_Pralka', 'Lazienka_Suszarka'} <= kupione


def test_budzet():
    suma = sum(p['cena'] * p['ilosc'] for p in Z if p['status'] == 'do kupienia' and not p.get('poza_budzetem') and p['kategoria'] != 'wykonczenie')
    assert suma <= 50000, suma


def test_kazda_pozycja_ma_link():
    for p in Z:
        if p['status'] == 'do kupienia':
            assert p['link'].startswith('https://') or p.get('poza_budzetem'), p['nazwa']


def test_lista_zakupow_linki():
    zle = []
    for p in Z:
        if not p.get('link'):
            continue
        r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-L', '--max-time', '10', '-A',
                            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36', p['link']],
                           capture_output=True, text=True)
        if r.stdout == '403' and any(d in p['link'] for d in ANTYBOT):
            continue
        if not r.stdout.startswith(('2', '3')):
            zle.append((p['nazwa'], r.stdout, p['link']))
    assert zle == []


def test_wymiary_zgodne_z_modelem():
    from meble import wszystkie
    bb = {m.nazwa: m.bbox() for m in wszystkie()}
    zle = []
    for p in Z:
        if not p.get('wymiar_cm'):
            continue
        b = bb[p['meble'][0]]
        model = sorted([(b[1] - b[0]) * 100, (b[3] - b[2]) * 100], reverse=True)
        sz, gl, wy = p['wymiar_cm']
        prod = sorted([sz, gl], reverse=True)
        if any(abs(a - c) > 3 for a, c in zip(model, prod)):
            zle.append((p['nazwa'], [round(v) for v in model], prod))
        if wy is not None and abs((b[5] - b[4]) * 100 - wy) > 3:
            zle.append((p['nazwa'], 'wys', round((b[5] - b[4]) * 100), wy))
    assert zle == []
