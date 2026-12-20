from geom import DRZWI, GRZEJNIKI, GNIAZDKA, w_pokoju

TOL = 0.005
BUFOR_GRZEJNIKA = 0.10
PRZEJSCIA = {
    'przedpokoj_glowny': (2.10, 5.27, 0.65, 1.40),
    'przedpokoj_sypialnia': (2.14, 2.95, 1.40, 3.088),
    'salon_zachod': (5.30, 6.05, 0.66, 4.24),
    'kuchnia': (6.00, 7.20, 0.66, 1.40),
    'salon_balkon': (6.20, 7.40, 6.30, 7.00),
    'sypialnia_stopy': (2.12, 3.07, 3.90, 6.90),
    'biuro_wejscie': (4.20, 4.70, 3.30, 4.60),
    'lazienka_srodek': (0.90, 1.85, 0.66, 2.15),
}


def _przecina(a, b, tol=TOL):
    return all(a[2 * i] < b[2 * i + 1] - tol and b[2 * i] < a[2 * i + 1] - tol for i in range(len(a) // 2))


def _kolidujace(meble):
    return [m for m in meble if m.kolizja]


def skrzydla(meble):
    out = []
    for n, d in DRZWI.items():
        s0, s1 = sorted((d['sciana'], d['sciana'] + d['w_strone'] * d['szer']))
        r = (d['od'], d['do'], s0, s1, 0.0, 2.0) if d['os'] == 'x' else (s0, s1, d['od'], d['do'], 0.0, 2.0)
        out += [f'{m.nazwa} w skrzydle drzwi {n}' for m in _kolidujace(meble) if _przecina(m.bbox(), r)]
    return out


def grzejniki(meble):
    out = []
    for n, g in GRZEJNIKI.items():
        x0, x1, y0, y1, z0, z1 = g['bbox']
        f = g['front']; b = BUFOR_GRZEJNIKA
        r = {'+x': (x0, x1 + b, y0, y1), '-x': (x0 - b, x1, y0, y1), '+y': (x0, x1, y0, y1 + b), '-y': (x0, x1, y0 - b, y1)}[f] + (z0, z1)
        out += [f'{m.nazwa} przy grzejniku {n}' for m in _kolidujace(meble) if _przecina(m.bbox(), r)]
    return out


def gniazdka(meble):
    out = []
    for n, (x, y, z) in GNIAZDKA.items():
        p = (x - 0.03, x + 0.03, y - 0.03, y + 0.03, z - 0.03, z + 0.03)
        out += [f'{m.nazwa} zaslania gniazdko {n}' for m in meble
                if m.pelny and not m.otwor_na_gniazdko and m.kolizja and _przecina(m.bbox(), p, tol=0)]
    return out


def przejscia(meble):
    out = []
    for n, (x0, x1, y0, y1) in PRZEJSCIA.items():
        r = (x0, x1, y0, y1, 0.0, 1.8)
        out += [f'{m.nazwa} w przejsciu {n}' for m in _kolidujace(meble) if not m.na_scianie and _przecina(m.bbox(), r)]
    return out


def nakladanie(meble):
    k = _kolidujace(meble); out = []
    for i in range(len(k)):
        for j in range(i + 1, len(k)):
            if _przecina(k[i].bbox(), k[j].bbox()):
                out.append(f'{k[i].nazwa} nachodzi na {k[j].nazwa}')
    return out


def obrys(meble):
    out = []
    for m in meble:
        x0, x1, y0, y1, _, _ = m.bbox()
        ex, ey = min(0.01, (x1 - x0) / 4), min(0.01, (y1 - y0) / 4)
        if not all(w_pokoju(m.pokoj, x, y) for x, y in ((x0 + ex, y0 + ey), (x1 - ex, y0 + ey), (x1 - ex, y1 - ey), (x0 + ex, y1 - ey))):
            out.append(f'{m.nazwa} poza pokojem {m.pokoj}')
    return out
