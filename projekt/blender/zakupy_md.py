import json
import os

TU = os.path.dirname(os.path.abspath(__file__))
POKOJE = [('kuchnia', 'Kuchnia i bar'), ('salon', 'Salon'), ('sypialnia', 'Sypialnia'), ('biuro', 'Biuro'),
          ('lazienka', 'Łazienka'), ('przedpokoj', 'Przedpokój')]


def zl(v):
    return f"{v:,.0f}".replace(',', ' ') + ' zł'


def wiersz(p):
    link = f"[link]({p['link']})" if p['link'] else '—'
    suma = p['cena'] * p['ilosc']
    return f"| {p['nazwa']} | {p['ilosc']} | {zl(p['cena']) if p['cena'] else '—'} | {zl(suma) if suma else '—'} | {link} | {p['uwagi']} |"


def generuj():
    Z = json.load(open(os.path.join(TU, 'zakupy.json')))
    budzet = [p for p in Z if p['status'] == 'do kupienia' and not p.get('poza_budzetem') and p['kategoria'] != 'wykonczenie']
    wyk = [p for p in Z if p['kategoria'] == 'wykonczenie']
    suma = sum(p['cena'] * p['ilosc'] for p in budzet)
    l = ['# Lista zakupów — mieszkanie 2.C9.07', '',
         f"**Meble, AGD do zabudowy, oświetlenie, tekstylia:** {zl(suma)} z budżetu 50 000 zł (rezerwa {zl(50000 - suma)}).",
         f"**Wykończenie (podłoga, płytki) — osobno:** {zl(sum(p['cena'] * p['ilosc'] for p in wyk))}.", '',
         'Ceny z wyników wyszukiwania (grudzień 2026) lub orientacyjne — sprawdź przed zakupem. '
         'Media Expert, RTV Euro AGD i Leroy Merlin blokują automatyczne sprawdzanie linków.', '']
    naglowek = ['| Produkt | Szt. | Cena | Razem | Sklep | Uwagi |', '|---|---|---|---|---|---|']
    for kod, tytul in POKOJE:
        poz = [p for p in budzet if p['pokoj'] == kod]
        l += [f"## {tytul} — {zl(sum(p['cena'] * p['ilosc'] for p in poz))}", ''] + naglowek + [wiersz(p) for p in poz] + ['']
    l += ['## Wykończenie (poza budżetem mebli)', ''] + naglowek + [wiersz(p) for p in wyk] + ['']
    l += ['## Już kupione', ''] + [f"- {p['nazwa']}" for p in Z if p['status'] == 'kupione'] + ['']
    l += ['## Poza budżetem (sprzęt)', ''] + [f"- {p['nazwa']}" for p in Z if p.get('poza_budzetem')] + ['']
    open(os.path.join(TU, '..', 'lista-zakupow.md'), 'w').write('\n'.join(l))
    return suma


if __name__ == '__main__':
    print(generuj())
