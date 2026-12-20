import html
import json
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image, ImageChops

PDF = Path(__file__).resolve().parent
M2 = PDF.parent
REND = M2 / 'rendery' / 'meble'
WYM = M2 / 'rendery' / 'wymiary'
BUILD = PDF / 'build'
WYNIK = PDF / 'mieszkanie98_projekt.pdf'
DATA = '12.12.2026'

POKOJE = [
    ('s', 'Pokój dzienny'), ('k', 'Aneks kuchenny i jadalnia'), ('p', 'Przedpokój'),
    ('y', 'Sypialnia'), ('l', 'Łazienka'), ('w', 'Wykończenie'), ('a', 'RTV/AGD – przykłady'),
]

PODPISY = {
    '01_salon': 'Pokój dzienny: sofa rozkładana GRÄLVIKEN (dodatkowe spanie 140×195), stolik LACK, dywan, wyjście na balkon',
    '02_salon_tv': 'Pokój od balkonu: TV 43″ na szafce LACK, w tle aneks ze stołem VIHALS i drzwi wejściowe',
    '03_kuchnia': 'Aneks: METOD w L, białe fronty, blat jasny dąb, czarne uchwyty; nad okapem pusto – kratka wentylacyjna odkryta',
    '04_przedpokoj': 'Przedpokój: lustro NISSEDAL na szachcie, wieszak TJUSIG, szafka na buty BISSA przy drzwiach',
    '05_sypialnia': 'Sypialnia: łóżko BRIMNES 160×200 z szufladami, dwa stoliki nocne, zasłony MERETE',
    '06_sypialnia_szafa': 'Sypialnia: szafa PAX 200 (4 drzwi) przy ścianie łazienki',
    '07_lazienka': 'Łazienka: wanna 170×70 z parawanem, szafka z umywalką ENHET/TVÄLLEN, białe płytki 30×60 do 2 m',
    '08_lazienka_wc_pralka': 'Łazienka: pralka slim (gł. 45 cm) obok WC kompakt, grzejnik drabinkowy',
    '20_3D_pd_zach': 'Od południowego zachodu',
    '21_3D_pd_wsch': 'Od południowego wschodu',
    '22_3D_pn_wsch': 'Od północnego wschodu',
    '23_3D_pn_zach': 'Od północnego zachodu',
}

ELEWACJE = [
    ('elewacja_K1', 'Aneks – ściana z płytą i okapem: kratka K3 zostaje odkryta'),
    ('elewacja_K2', 'Aneks – ściana ze zlewem: woda i odpływ pod szafką zlewową'),
    ('elewacja_L1', 'Łazienka – wanna, umywalka, szacht'),
    ('elewacja_L2', 'Łazienka – WC i pralka'),
]

TOP = {'IKEA': 120, 'Castorama': 255, 'MediaMarkt': 210}

ROBOCIZNA = [
    ('Panele z podkładem i listwami (~38 m²)', '47,50–80 zł/m²', 1805, 3040),
    ('Malowanie ścian i sufitów (~150 m²)', '23,60–38 zł/m²', 3540, 5700),
    ('Glazura i gres w łazience (~23 m²)', '113–182 zł/m²', 2599, 4140),
    ('Montaż drzwi z ościeżnicą ×2', '379–650 zł/szt.', 758, 1300),
    ('Biały montaż (wanna, WC, umywalka, baterie)', 'ryczałt', 692, 1150),
    ('Montaż kuchni IKEA', 'ryczałt', 650, 1300),
]
ZRODLA_ROB = [
    'https://kb.pl/cenniki/miejskie/remonty-mieszkan/lodz/',
    'https://kb.pl/cenniki/miejskie/remont-lazienki/lodz/',
    'https://kb.pl/cenniki/miejskie/montaz-drzwi/lodz/',
    'https://muratordom.pl/remont-domu/odnawianie-wnetrz/ile-kosztuje-remont-w-2026-roku-cennik-uslug-remontowych-i-budowlanych-aa-p42H-hMDE-yQG5.html',
]

UWAGI = [
    f'Ceny z {DATA}, sprawdzone na stronach sklepów – mogą się zmienić. Łóżko BRIMNES i stoliki nocne liczone w cenie zwykłej; z kartą IKEA Family taniej o 160 zł (do 31.12.2026).',
    'Wymiary z odręcznych kartek: długości pokoi nie sumują się co do centymetra (różnice ok. ±5 cm rozłożone), ściany przyjęte pod kątem prostym. Przed zamówieniem kuchni i szaf PAX zmierzyć na miejscu.',
    '„Skosy” w modelu to: podciąg 46 cm wzdłuż ściany wschodniej pokoju (spód na 230 cm), pilaster 85 cm przy aneksie i słup 56×27 cm przy balkonie. Szafki górne kończą się na 225 cm, pod podciągiem.',
    'Aneks: kratka wentylacyjna nad płytą musi zostać odkryta, dlatego nad okapem nie ma szafki. Okap LAGAN pracuje tylko w obiegu zamkniętym z filtrem węglowym – nie wolno go podłączać do kratki.',
    'Płyta Midea ma 7,4 kW i wymaga przyłącza siłowego. Jeśli go nie ma, trzeba wybrać płytę z ograniczeniem mocy pod zwykłe gniazdo albo zlecić elektrykowi doprowadzenie przewodu.',
    'Lodówka stoi we wnęce ok. 60 cm między szafką zlewową a pilastrem – szerokość lodówki max ok. 57 cm (przykładowa Beko ma 54 cm).',
    'Przedpokój: włącznik P5 wypada za bokiem szafy PAX 100. Elektryk przenosi puszkę ok. 10 cm w prawo albo zamiast PAX 100 wchodzi szafa 75 cm.',
    'Łazienka: wanna 170 cm we wnęce ok. 173 cm – sprawdzić przed zakupem (jeśli mniej, wanna 160×70). Pralka slim 45 cm głębokości mieści się obok WC.',
    'Drzwi OPP Klasyk 80 w wersji prawej – przed zakupem sprawdzić kierunek otwierania i grubość ścian (ościeżnice regulowane 100–140 mm).',
    'Zasłony zamiast rolet. Rolety dzień-noc (balkon + okno sypialni) to opcja za ok. 280 zł. Biurka brak – w sypialni się nie mieści; rozkładany stół VIHALS służy też do pracy.',
    'RTV/AGD to przykłady do budżetu – model wybierzecie sami. Pościel, ręczniki i drobne dekoracje poza budżetem.',
]


def zl(v):
    return f'{v:,.0f}'.replace(',', ' ') + ' zł'


def esc(t):
    return html.escape(str(t))


def przytnij_marg(im, prog=12, zapas=30):
    rgb = im.convert('RGB')
    tlo = rgb.getpixel((2, 2))
    diff = ImageChops.difference(rgb, Image.new('RGB', rgb.size, tlo)).convert('L')
    box = diff.point(lambda p: 255 if p > prog else 0).getbbox()
    if not box:
        return rgb
    x0, y0, x1, y1 = box
    return rgb.crop((max(0, x0 - zapas), max(0, y0 - zapas), min(rgb.width, x1 + zapas), min(rgb.height, y1 + zapas)))


def jpg(src, dst, szer, auto=False):
    im = Image.open(src).convert('RGB')
    if auto:
        im = przytnij_marg(im)
    if im.width > szer:
        im = im.resize((szer, round(im.height * szer / im.width)), Image.LANCZOS)
    im.save(dst, quality=84, optimize=True)
    return dst.name


def zrzut(p, dst):
    src = PDF / 'zrzuty' / f"{p['id']}.jpeg"
    if not src.exists():
        return None
    im = Image.open(src).convert('RGB')
    t = TOP.get(p['sklep'], 100)
    h = min(760, im.height - t)
    im = im.crop((0, t, im.width, t + h)).resize((640, round(h * 640 / im.width)), Image.LANCZOS)
    im.save(dst, quality=80, optimize=True)
    return dst.name


def strona_renderu(pliki, siatka=False, tytul=''):
    kl = 'siatka' if siatka else 'para'
    h = f'<h2>{esc(tytul)}</h2>' if tytul else ''
    figury = ''.join(
        f'<figure><img src="{esc(src)}"><figcaption>{esc(pod)}</figcaption></figure>' for src, pod in pliki)
    return f'<section class="strona render {kl}">{h}{figury}</section>'


def main():
    BUILD.mkdir(exist_ok=True)
    produkty = json.loads((PDF / 'produkty.json').read_text())
    pngs = sorted(REND.glob('*.png'))
    wnetrza = [p for p in pngs if int(p.name[:2]) < 20]
    przekroje = [p for p in pngs if 20 <= int(p.name[:2]) < 24]
    rzut = REND / '24_rzut_meble.png'
    rzut_wym = WYM / '00_rzut_wymiary.png'

    r_wn = [(jpg(p, BUILD / f'{p.stem}.jpg', 1800), PODPISY.get(p.stem, p.stem)) for p in wnetrza]
    r_3d = [(jpg(p, BUILD / f'{p.stem}.jpg', 1400, auto=True), PODPISY.get(p.stem, p.stem)) for p in przekroje]
    r_el = [(jpg(WYM / f'{n}.png', BUILD / f'{n}.jpg', 1400, auto=True), pod) for n, pod in ELEWACJE if (WYM / f'{n}.png').exists()]
    f_rzut = jpg(rzut, BUILD / 'rzut_meble.jpg', 2000, auto=True) if rzut.exists() else None
    f_wym = jpg(rzut_wym, BUILD / 'rzut_wymiary.jpg', 2000, auto=True) if rzut_wym.exists() else None

    for p in produkty:
        p['img'] = zrzut(p, BUILD / f"z_{p['id']}.jpg")

    budzet = []
    for pref, nazwa in POKOJE:
        grupa = [p for p in produkty if p['id'].startswith(pref)]
        budzet.append((nazwa, len(grupa), sum(p['koszt'] for p in grupa if not p.get('przyklad')),
                       sum(p['koszt'] for p in grupa if p.get('przyklad'))))
    suma_m = sum(b[2] for b in budzet)
    suma_r = sum(b[3] for b in budzet)
    rob_min = sum(r[2] for r in ROBOCIZNA)
    rob_max = sum(r[3] for r in ROBOCIZNA)

    hero = r_wn[0][0] if r_wn else ''
    paleta = [('#f7f6f3', 'biel'), ('#d2b48c', 'jasny dąb'), ('#bdb9b2', 'szary len'),
              ('#ece6da', 'kremowe dodatki'), ('#4a4a48', 'antracyt'), ('#1d1d1b', 'czarne uchwyty')]
    sw = ''.join(f'<div class="sw"><i style="background:{c}"></i>{esc(n)}</div>' for c, n in paleta)

    czesci = []
    czesci.append(f'''
<section class="strona okladka">
  <div class="tyt">
    <p class="kicker">Projekt wnętrza · mieszkanie nr 98 · {DATA}</p>
    <h1>Mieszkanie nr 98<br><em>pod wynajem</em></h1>
    <p class="lead">Prosty, jasny standard, który łatwo utrzymać: białe fronty, jasny dąb na podłodze i blacie,
    szare tkaniny, czarne uchwyty. Wszystko to istniejące produkty z polskich sklepów (IKEA, Castorama, MediaMarkt) – z linkiem i ceną.</p>
  </div>
  <img class="hero" src="{esc(hero)}">
  <div class="liczby">
    <div><b>{zl(suma_m)}</b><span>meble i materiały<br>+ {zl(suma_r)} RTV/AGD</span></div>
    <div><b>{rob_min / 1000:.0f}–{rob_max / 1000:.0f} tys. zł</b><span>robocizna<br>(stawki Łódź 2026)</span></div>
    <div><b>{len(produkty)}</b><span>pozycji z linkami<br>i zrzutami stron</span></div>
    <div><b>~40,5 m²</b><span>podłogi w pokojach,<br>przedpokoju i łazience</span></div>
  </div>
  <div class="paleta">{sw}</div>
  <ol class="spis">
    <li>Wizualizacje wnętrz</li><li>Przekroje 3D i rzuty</li><li>Ściany z instalacjami</li>
    <li>Lista zakupów</li><li>Budżet i robocizna</li><li>Uwagi do sprawdzenia</li>
  </ol>
</section>''')

    for i in range(0, len(r_wn), 2):
        czesci.append(strona_renderu(r_wn[i:i + 2]))
    if r_3d:
        czesci.append(strona_renderu(r_3d, siatka=True, tytul='Przekroje 3D z meblami'))
    if f_rzut:
        czesci.append(f'<section class="strona plan"><h2>Rzut z meblami</h2><img src="{esc(f_rzut)}"></section>')
    if f_wym:
        czesci.append(f'''<section class="strona plan"><h2>Rzut z wymiarami rzeczywistymi</h2><img src="{esc(f_wym)}">
<p>Wymiary w cm, z kartek. Wysokość pomieszczeń 257 cm, podciąg (linia przerywana) – spód na 230 cm. Pełny zestaw 15 widoków ścian i 6 widoków 3D: folder rendery/wymiary.</p></section>''')
    if r_el:
        czesci.append(strona_renderu(r_el, siatka=True, tytul='Ściany z instalacjami'))

    karty = []
    for pref, nazwa in POKOJE:
        grupa = [p for p in produkty if p['id'].startswith(pref)]
        if not grupa:
            continue
        kk = []
        for p in grupa:
            dom = urlparse(p['url']).netloc.replace('www.', '') if p.get('url') else ''
            wym = f'<span>{esc(p["wym"])}</span>' if p.get('wym') else ''
            obraz = (f'<a href="{esc(p["url"])}"><img src="{esc(p["img"])}"></a>' if p.get('img')
                     else '<div class="brak">brak zrzutu</div>')
            tag = '<span class="tag">przykład</span>' if p.get('przyklad') else ''
            kk.append(f'''<div class="karta">
  {obraz}
  <div class="opis"><b class="id">{esc(p["id"])}</b> {esc(p["nazwa"])}{tag}</div>
  <div class="meta"><span class="cena">{esc(p["cena"])}</span><span>× {esc(p["ilosc"])}</span>{wym}<span>= {zl(p["koszt"])}</span></div>
  <div class="link"><a href="{esc(p["url"])}">{esc(p["sklep"])} · {esc(dom)} ↗</a></div>
</div>''')
        karty.append(f'<h2 class="pokoj">{esc(nazwa)}</h2><div class="karty">{"".join(kk)}</div>')
    czesci.append(f'<section class="produkty"><h1 class="dzial">Lista zakupów</h1>{"".join(karty)}</section>')

    uw = ''.join(f'<li>{esc(u)}</li>' for u in UWAGI)
    b_w = ''.join(f'<tr><td>{esc(n)}</td><td class="r">{c}</td><td class="r">{zl(m) if m else "–"}</td><td class="r">{zl(r) if r else "–"}</td></tr>'
                  for n, c, m, r in budzet)
    r_w = ''.join(f'<tr><td>{esc(n)}</td><td>{esc(st)}</td><td class="r nw">{zl(a)} – {zl(b)}</td></tr>' for n, st, a, b in ROBOCIZNA)
    zr = ' · '.join(f'<a href="{esc(u)}">{esc(urlparse(u).netloc.replace("www.", "") + urlparse(u).path[:38])}</a>' for u in ZRODLA_ROB)
    czesci.append(f'''
<section class="tekst">
  <h2>Budżet</h2>
  <table class="tab budzet">
    <tr><th>grupa</th><th class="r">pozycji</th><th class="r">meble i materiały</th><th class="r">RTV/AGD (przykład)</th></tr>{b_w}
    <tr class="suma"><td>Razem</td><td class="r">{len(produkty)}</td><td class="r">{zl(suma_m)}</td><td class="r">{zl(suma_r)}</td></tr>
  </table>
  <h3>Robocizna – orientacyjnie (Łódź 2026, brutto)</h3>
  <table class="tab budzet">
    <tr><th>zakres</th><th>stawka</th><th class="r">koszt</th></tr>{r_w}
    <tr class="suma"><td><b>Razem robocizna</b></td><td></td><td class="r nw"><b>{zl(rob_min)} – {zl(rob_max)}</b></td></tr>
  </table>
  <p class="drobne">Źródła stawek: {zr}. Meble IKEA (szafy PAX, łóżko, sofa) do samodzielnego montażu albo usługa IKEA – poza tabelą.</p>
  <p><b>Całość:</b> {zl(suma_m)} materiały i meble + {zl(suma_r)} RTV/AGD + {zl(rob_min)}–{zl(rob_max)} robocizna
  = <b>{zl(suma_m + suma_r + rob_min)} – {zl(suma_m + suma_r + rob_max)}</b>.</p>
  <h2 style="margin-top:4mm">Uwagi do sprawdzenia</h2>
  <ul class="uwagi">{uw}</ul>
</section>''')

    css = (PDF / 'styl.css').read_text()
    dok = f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>Mieszkanie nr 98 – projekt</title><style>{css}</style></head><body>{"".join(czesci)}</body></html>'
    plik = BUILD / 'projekt.html'
    plik.write_text(dok)
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=10000', f'--print-to-pdf={WYNIK}', plik.as_uri()],
                   check=True, capture_output=True)
    print(WYNIK, round(WYNIK.stat().st_size / 1e6, 1), 'MB', round(suma_m), round(suma_r))


if __name__ == '__main__':
    main()
