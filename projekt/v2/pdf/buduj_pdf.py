import html
import json
import math
import re
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image, ImageChops

PDF = Path(__file__).resolve().parent
V2 = PDF.parent
ROOT = V2.parent.parent
REND = ROOT / 'rendery' / 'v2' / 'meble'
WYM = ROOT / 'rendery' / 'v2' / 'wymiary'
BUILD = PDF / 'build'
WYNIK = PDF / 'mieszkanie_projekt.pdf'

POKOJE = [
    ('s', 'Salon'), ('j', 'Barek'), ('k', 'Kuchnia'), ('p', 'Przedpokój'),
    ('y', 'Sypialnia'), ('b', 'Biuro'), ('l', 'Łazienka'), ('f', 'Podłoga'),
]

PODPISY = {
    '01_salon_od_kuchni': 'Salon widziany od kuchni: sofa przed grzejnikiem, lamele orzechowe za TV',
    '02_salon_od_balkonu': 'Salon od balkonu: TV 55″ na lamelach, szafka RTV, jadalnia w tle',
    '03_jadalnia_salon': 'Półwysep: blat jak w kuchni, od kuchni szafka, od salonu lamele orzech, 2 hokery, lampion',
    '04_kuchnia': 'Kuchnia: METOD do sufitu, fronty orzech, marmur; nad zlewem górny moduł z plecionką (przewiew do kratki)',
    '05_przedpokoj': 'Przedpokój: szafa PAX 75 z lustrem w narożniku, obok ławka na buty i wieszak, szafka STÄLL',
    '06_sypialnia': 'Sypialnia: łóżko IDANÄS 160, projektor na półce nad zagłówkiem',
    '07_sypialnia_szafa': 'Sypialnia: szafa PAX 200 z drzwiami MEHAMN, pusta ściana pod projekcję',
    '08_biuro': 'Biuro: Wasze biurka 120×70 obok siebie pod lewą ścianą, BILLY, szafa we wnęce',
    '09_lazienka': 'Łazienka: walk-in 90 ze złotym profilem, trawertyn, umywalka 60 orzech',
    '10_lazienka_pralka_wc': 'Łazienka – wariant A (grzejnik przesunięty o 50 cm): pralka + suszarka w słupku',
    '10b_lazienka_pralka_wc': 'Łazienka – wariant B (grzejnik zostaje): sama pralka pod grzejnikiem, bez suszarki',
    '20_3D_pd_zach': 'Przekrój 3D – widok od południowego zachodu',
    '21_3D_pd_wsch': 'Przekrój 3D – widok od południowego wschodu',
    '22_3D_pn_wsch': 'Przekrój 3D – widok od północnego wschodu',
    '23_3D_pn_zach': 'Przekrój 3D – widok od północnego zachodu',
}

TOP = {
    'IKEA': 120, 'Castorama': 200, 'Łazienkaplus': 120, 'BRW': 170, 'Dekordia': 400,
    'Westwing': 110, 'sweeek': 80, 'Abra': 140, 'Arbiton': 60, 'FSPRO': 70, 'Ogony': 60, 'Ceneo': 50, 'JYSK': 200, 'Sklum': 130, 'qood.design': 35,
    'kolory-swiatla.pl': 290, 'MediaMarkt': 210, 'Emrawood (producent PL)': 120, 'Meb-Leb': 185, 'Vision of Veneer': 0,
}

PODLOGA = {
    'f01': ('laminat click, wodoodporny', 'AC5 · 8 mm', 'najtańszy, miodowy dąb, pływający – dylatacja 8–10 mm'),
    'f02': ('laminat click', 'AC4 · 8 mm', 'odcień bursztynowy, dostępny od ręki w Castoramie'),
    'f03': ('winyl SPC click', 'kl. 33 · 5 mm', 'wodoszczelny, cichszy niż laminat'),
    'f04': ('winyl LVT klejony', '2,5 mm', 'bez dylatacji – najlepszy pod brak listew'),
}

UWAGI = [
    'Ceny z 10.12.2026, sprawdzone na stronach sklepów; mogą się zmienić. Budżet nie obejmuje robocizny (poza montażem klimatyzacji).',
    'Łazienka, wariant A: pralka i suszarka w słupku (łącznik WPRO) przy odpływie L9 i wodzie L8b, grzejnik drabinkowy przesunięty o 50 cm w prawo. Grzejnik jest na wspólnej instalacji c.o., więc potrzebna pisemna zgoda spółdzielni, zrzut wody z pionu (zwykle płatny wg cennika spółdzielni, ok. 100–500 zł), przełożenie podzielnika ciepła i prace poza sezonem grzewczym (najwcześniej wiosna). Sama robota: ok. 900–2000 zł (źródła: trolek90.pl, zleca.pl, wykonczony.pl).',
    'Łazienka, wariant B (jeśli spółdzielnia nie zgodzi się na przesunięcie): grzejnik zostaje, pod nim sama pralka 60×60×85 (31 cm luzu do grzejnika), bez suszarki i bez łącznika WPRO; ręcznik na grzejniku, koszyk na pralce.',
    'Łazienka: jodełka z gresu 15×100 na całej podłodze, także w strefie prysznica – przy odpływie punktowym L7 glazurnik musi dociąć spadki (alternatywa: odpływ liniowy przy ścianie). Ściany w całości trawertyn 60×120, bez zieleni.',
    'Kuchnia: zabudowa nad zlewem do sufitu. Na dole szafka 60×60, nad nią moduł 60×40 z frontem z plecionki wiedeńskiej, w środku pusty, z wyciętym bokiem od strony kratki wentylacyjnej K7, żeby powietrze swobodnie przechodziło. Przed zamówieniem trzeba to uzgodnić z kominiarzem; jeśli się nie zgodzi, zostaje sama szafka 60×60. Front z plecionką robi Vision of Veneer, terminy od stycznia 2027.',
    'Półwysep zamiast stołu jest częścią kuchni: ten sam blat EKBACKEN na tej samej wysokości (91 cm), ciągnie się od zabudowy wschodniej. Od strony kuchni stoi szafka METOD 60×37 z frontem orzech, od salonu i od boku lamele orzech, na hokery zostaje ok. 22 cm nawisu.',
    'Biuro: Wasze biurka (blat jasny dąb, czarna rama) stoją obok siebie pod lewą ścianą, 11 cm od grzejnika. Półki LACK podniesione na 1,8 i 2,1 m, żeby nie zahaczać głową przy pracy na stojąco. Krzesła FLINTAN tylko jeśli nie macie swoich.',
    'Przedpokój: w narożniku szafa PAX 75 (drzwi orzech + lustro), obok ławka RBS-27 60 cm na buty i wieszak W-2 – do drzwi wejściowych zostaje 6 cm. Ławka zasłania dolną skrzynkę P4, a płaszcze częściowo górną P3: przy odczycie ławkę się odsuwa. Ławka i wieszak do zamówienia w konfiguratorze (orzech, siedzisko ecru, haczyki stare złoto).',
    'Sypialnia: projektor na półce nad zagłówkiem, obraz ok. 240×135 cm (108″) na wschodniej ścianie – ścianę zostawić gładką, matową, jasną.',
    'Model 3D vs produkt: NIVARO ma w rzeczywistości otwartą środkową wnękę (w modelu 3 fronty), fotel DUCO ma pionowe przeszycia, półka Cusko ma 60 cm (w modelu 80 cm) i jest tylko w sklepach stacjonarnych Castoramy.',
    'Klimatyzacja w bloku: zwykle potrzebna zgoda wspólnoty/spółdzielni na jednostkę zewnętrzną – zapytać przed zamówieniem montażu.',
    'Fronty qood.design (laminat EGGER orzech) robione na wymiar do korpusów METOD, także front półwyspu, minimalne zamówienie 1500 zł, realizacja do 4 tyg. + 2 tyg. przerwy świątecznej. Panel LYSEKIL chwilowo niedostępny w IKEA Łódź.',
    'Plakaty, rośliny, książki, świeczniki i tekstylia drobne to dekoracje ogólnodostępne (IKEA, H&M Home, Desenio, Castorama) – nie liczone w budżecie.',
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


def firmy():
    tekst = (V2 / 'research' / 'podloga_firmy.md').read_text()
    sekcja = tekst.split('## Firmy', 1)[1]
    wiersze = []
    for linia in sekcja.splitlines():
        if not linia.startswith('| ') or linia.startswith('| kat') or linia.startswith('|---'):
            continue
        kom = [k.strip() for k in linia.strip('|').split('|')]
        if len(kom) >= 6:
            wiersze.append(kom[:6])
    serwisy = re.findall(r'https://\S+', sekcja.split('Serwisy:', 1)[1].split('\n', 1)[0])
    return wiersze, serwisy


def tv_tabela(d):
    out = []
    for cale in (50, 55, 65, 75):
        diag = cale * 0.0254
        w = diag * 16 / math.hypot(16, 9)
        kat = math.degrees(2 * math.atan(w / 2 / d))
        out.append((cale, w, kat))
    return out


def strona_renderu(pliki, siatka=False):
    kl = 'siatka' if siatka else 'para'
    figury = ''.join(
        f'<figure><img src="{esc(src)}"><figcaption>{esc(pod)}</figcaption></figure>' for src, pod in pliki)
    return f'<section class="strona render {kl}">{figury}</section>'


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
    suma = suma_m + suma_r

    hero = r_wn[1][0] if len(r_wn) > 1 else (r_wn[0][0] if r_wn else '')
    paleta = [('#5b3a26', 'orzech'), ('#efe6d6', 'krem'), ('#2f4b3c', 'butelkowa zieleń'),
              ('#d8c6a6', 'trawertyn'), ('#b88a3b', 'mosiądz'), ('#1d1d1b', 'czerń pasów')]
    sw = ''.join(f'<div class="sw"><i style="background:{c}"></i>{esc(n)}</div>' for c, n in paleta)

    czesci = []
    czesci.append(f'''
<section class="strona okladka">
  <div class="tyt">
    <p class="kicker">Projekt wnętrza · Łódź · 10.12.2026</p>
    <h1>Mieszkanie<br><em>mid-century</em></h1>
    <p class="lead">Orzech, kremowa sofa, zielony welur, pasiasty dywan, mosiężne kule i lampiony,
    jodełka na podłodze. Wszystko w projekcie to istniejące produkty z polskich sklepów – z linkiem i ceną.</p>
  </div>
  <img class="hero" src="{esc(hero)}">
  <div class="liczby">
    <div><b>{zl(suma_m)}</b><span>meble i materiały<br>+ {zl(suma_r)} RTV/AGD</span></div>
    <div><b>{len(produkty)}</b><span>pozycji ze sklepów<br>IKEA, BRW, Castorama…</span></div>
    <div><b>55″</b><span>telewizor przy ~1,9 m<br>od oczu na sofie</span></div>
    <div><b>~52 m²</b><span>podłogi w jodełkę<br>(46 m² + zapas)</span></div>
  </div>
  <div class="paleta">{sw}</div>
  <ol class="spis">
    <li>Wizualizacje wnętrz</li><li>Przekroje 3D i rzuty</li><li>Telewizor i podłoga</li>
    <li>Lista zakupów ze zrzutami</li><li>Budżet</li><li>Fachowcy w Łodzi</li>
  </ol>
</section>''')

    for i in range(0, len(r_wn), 2):
        czesci.append(strona_renderu(r_wn[i:i + 2]))
    if r_3d:
        czesci.append(strona_renderu(r_3d, siatka=True))
    if f_rzut:
        czesci.append(f'<section class="strona plan"><h2>Rzut z meblami</h2><img src="{esc(f_rzut)}"></section>')
    if f_wym:
        czesci.append(f'<section class="strona plan"><h2>Rzut z wymiarami rzeczywistymi</h2><img src="{esc(f_wym)}"></section>')

    odl = 1.90
    tv_w = ''.join(
        f'<tr class="{"wyb" if c == 55 else ""}"><td>{c}″</td><td>{w * 100:.0f} cm</td><td>{k:.0f}°</td>'
        f'<td>{"za mały" if k < 30 else "zalecany" if c == 55 else "maksimum (kino)" if k <= 42 else "za duży"}</td></tr>'
        for c, w, k in tv_tabela(odl))
    pod = [p for p in produkty if p['id'] in PODLOGA]
    pod_w = ''.join(
        f'<tr><td><a href="{esc(p["url"])}">{esc(p["nazwa"])}</a><br><small>{esc(p["sklep"])}</small></td>'
        f'<td>{esc(PODLOGA[p["id"]][0])}<br><small>{esc(PODLOGA[p["id"]][1])}</small></td>'
        f'<td class="r">{esc(p["cena"])}</td><td>{esc(PODLOGA[p["id"]][2])}</td></tr>' for p in pod)
    fs = next(p for p in produkty if p['id'] == 'f05')
    czesci.append(f'''
<section class="strona tekst">
  <h2>Telewizor – ile cali?</h2>
  <p>Ekran na ścianie z lamelami, oczy na sofie ok. <b>{odl:.1f} m</b> od ekranu
  (sofa 88 cm głęboka, plecy przy grzejniku). Kąt widzenia 30° (SMPTE) to minimum, 40° (THX) to efekt kina.</p>
  <table class="tab">
    <tr><th>przekątna</th><th>szerokość</th><th>kąt widzenia</th><th>ocena</th></tr>{tv_w}
  </table>
  <p class="wniosek"><b>Wybór: 55″</b> (dowolny model, np. LG OLED 55C6, ok. 122,5 cm szerokości). Mieści się na lamelach 180 cm i szafce RTV 180 cm.
  65″ to górna granica – tylko jeśli głównie filmy. 75″ zdominuje salon.</p>

  <h2>Podłoga w jodełkę</h2>
  <p>Ok. <b>46 m²</b> (pokoje, przedpokój, kuchnia) + 10–15% zapasu na docinki = <b>51–53 m²</b>.
  Robocizna w Łodzi: panele 44–47,50 zł/m², jodełka ok. 2× drożej (~90 zł/m² → ok. 4–4,5 tys. zł).</p>
  <table class="tab">
    <tr><th>produkt</th><th>typ</th><th>cena</th><th>uwagi</th></tr>{pod_w}
  </table>
  <h3>Bez listew przypodłogowych</h3>
  <p>Profil podtynkowy <a href="{esc(fs["url"])}">FSPRO F1.2015</a> (aluminium, 24 zł/mb, ok. 70 mb ≈ 1,7 tys. zł)
  montowany <b>przed tynkiem/gładzią</b> – ściana kończy się równo, a szczelina chowa dylatację 8–10 mm paneli pływających.
  Najprościej: winyl klejony (bez dylatacji). Kontakt FSPRO: +48 733 492 490, fspro@fspro.pl.
  Alternatywy: <a href="https://4wall.pl/664_ukryte-listwy-przypodlogowe-">4wall.pl</a>,
  <a href="https://wallup.pl/oferta/listwy-podtynkowe/">WALL UP</a> (+48 604 932 411).</p>
</section>''')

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
                     else '<div class="brak">model dobierze instalator</div>')
            tag = '<span class="tag">przykład</span>' if p.get('przyklad') else ''
            kk.append(f'''<div class="karta">
  {obraz}
  <div class="opis"><b class="id">{esc(p["id"])}</b> {esc(p["nazwa"])}{tag}</div>
  <div class="meta"><span class="cena">{esc(p["cena"])}</span><span>× {esc(p["ilosc"])}</span>{wym}</div>
  <div class="link"><a href="{esc(p["url"])}">{esc(p["sklep"])} · {esc(dom)} ↗</a></div>
</div>''')
        karty.append(f'<h2 class="pokoj">{esc(nazwa)}</h2><div class="karty">{"".join(kk)}</div>')
    czesci.append(f'<section class="produkty"><h1 class="dzial">Lista zakupów</h1>{"".join(karty)}</section>')

    b_w = ''.join(f'<tr><td>{esc(n)}</td><td class="r">{c}</td><td class="r">{zl(m)}</td><td class="r">{zl(r) if r else "–"}</td></tr>'
                  for n, c, m, r in budzet)
    uw = ''.join(f'<li>{esc(u)}</li>' for u in UWAGI)
    czesci.append(f'''
<section class="strona tekst">
  <h2>Budżet</h2>
  <table class="tab budzet">
    <tr><th>pomieszczenie</th><th class="r">pozycji</th><th class="r">meble i materiały</th><th class="r">RTV/AGD (przykład)</th></tr>{b_w}
    <tr class="suma"><td>Razem</td><td class="r">{len(produkty)}</td><td class="r">{zl(suma_m)}</td><td class="r">{zl(suma_r)}</td></tr>
  </table>
  <p class="drobne">Razem z RTV/AGD: {zl(suma)}. RTV/AGD to przykłady do budżetu – model wybierzecie sami.
  Pralka, suszarka i biurka już są – poza budżetem. Względem wersji z 09.12 (76 875 zł) taniej o {zl(76875 - suma)}:
  fronty laminat zamiast forniru, barek zamiast stołu z 4 krzesłami, ławka zamiast 2 szaf PAX, tańszy zestaw prysznicowy, plafon i krzesła biurowe.</p>
  <h2>Uwagi</h2>
  <ul class="uwagi">{uw}</ul>
</section>''')

    fw, serwisy = firmy()
    kat_nazwy = {'podłogi': 'Podłogi / jodełka', 'wykończenia': 'Wykończenia pod klucz', 'meble': 'Meble i kuchnie na wymiar',
                 'klima': 'Klimatyzacja', 'projekt': 'Projektanci (opcjonalnie)'}
    f_rows = ''
    ost = None
    for kat, nazwa, tel, www, adres, zrodlo in fw:
        if kat != ost:
            f_rows += f'<tr class="kat"><td colspan="4">{esc(kat_nazwy.get(kat, kat))}</td></tr>'
            ost = kat
        strona, _, mail = www.partition(' / ')
        url = zrodlo if zrodlo.startswith('http') else f'https://{strona}'
        f_rows += (f'<tr><td><a href="{esc(url)}">{esc(nazwa)}</a></td><td class="nw">{esc(tel)}</td>'
                   f'<td>{esc(strona)}<br><small>{esc(mail)}</small></td><td>{esc(adres)}</td></tr>')
    s_links = ' · '.join(f'<a href="{esc(u)}">{esc(urlparse(u).netloc.replace("www.", "") + urlparse(u).path)}</a>' for u in serwisy)
    czesci.append(f'''
<section class="strona tekst">
  <h2>Fachowcy – Łódź i okolice</h2>
  <table class="tab firmy">
    <tr><th>firma</th><th>telefon</th><th>www / e-mail</th><th>adres</th></tr>{f_rows}
  </table>
  <p class="drobne">Więcej ofert z opiniami: {s_links}</p>
  <p class="drobne">Kolejność prac pod brak listew: elektryka i hydraulika → profile podtynkowe FSPRO → tynk/gładź →
  łazienka i zellige → podłoga → kuchnia i zabudowy PAX → malowanie poprawki → klimatyzacja → meble.</p>
</section>''')

    css = (PDF / 'styl.css').read_text()
    dok = f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>Mieszkanie – projekt</title><style>{css}</style></head><body>{"".join(czesci)}</body></html>'
    plik = BUILD / 'projekt.html'
    plik.write_text(dok)
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=10000', f'--print-to-pdf={WYNIK}', plik.as_uri()],
                   check=True, capture_output=True)
    print(WYNIK, round(WYNIK.stat().st_size / 1e6, 1), 'MB')


if __name__ == '__main__':
    main()
