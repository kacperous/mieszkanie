import sys
import os
import math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
from mathutils import Vector
import wymiary as W
import bl_lib as L

TU = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(TU, 'mieszkanie2.blend')

KOLORY = {
    'sciana': (0.93, 0.92, 0.90), 'sciana_rzut': (0.16, 0.16, 0.17), 'podloga': (0.80, 0.78, 0.74),
    'podloga_laz': (0.74, 0.76, 0.78), 'sufit': (0.95, 0.95, 0.95), 'rama': (0.97, 0.97, 0.97),
    'szklo': (0.62, 0.78, 0.88), 'grzejnik': (0.98, 0.98, 0.98), 'grzejnik_rzut': (0.95, 0.55, 0.15),
    'txt': (0.0, 0.0, 0.0), 'wym': (0.01, 0.04, 0.22), 'maska': (1.0, 1.0, 1.0), 'gniazdko': (0.84, 0.15, 0.16),
    'wlacznik': (1.0, 0.50, 0.05), 'woda_c': (0.89, 0.10, 0.11), 'woda_z': (0.12, 0.47, 0.71),
    'odplyw': (0.35, 0.24, 0.12), 'wentylacja': (0.45, 0.45, 0.48), 'swiatlo': (0.95, 0.76, 0.0),
    'domofon': (0.56, 0.27, 0.68), 'skrzynka': (0.09, 0.63, 0.52), 'puszka_tv': (0.09, 0.75, 0.81),
    'drzwi_rzut': (0.35, 0.35, 0.38), 'tytul': (0.0, 0.0, 0.0),
}

M = {}


def materialy():
    for k, c in KOLORY.items():
        M[k] = L.material('V2_' + k, c, alpha=0.35 if k == 'szklo' else 1.0)


def sciany(kol):
    for nazwa, (x0, x1, y0, y1) in W.BRYLY:
        s = L.Siatka()
        s.box(x0, x1, y0, y1, 0.0, W.H)
        s.obiekt(nazwa, M['sciana'], kol)
    kp = L.kolekcja('V2_Podciagi', bpy.data.collections['V2_Budynek'])
    for nazwa, (x0, x1, y0, y1), z0 in W.PODCIAGI:
        s = L.Siatka()
        s.box(x0, x1, y0, y1, z0, W.H)
        s.obiekt(nazwa, M['sciana'], kp)
    for d in W.SCIANY_Z_OTWORAMI:
        s = L.Siatka()
        cur = d['a0']
        for (_, o0, o1, z0, z1) in sorted(d['otwory'], key=lambda o: o[1]):
            if d['os'] == 'x':
                s.box(cur, o0, d['t0'], d['t1'], 0, W.H)
                s.box(o0, o1, d['t0'], d['t1'], 0, z0)
                s.box(o0, o1, d['t0'], d['t1'], z1, W.H)
            else:
                s.box(d['t0'], d['t1'], cur, o0, 0, W.H)
                s.box(d['t0'], d['t1'], o0, o1, 0, z0)
                s.box(d['t0'], d['t1'], o0, o1, z1, W.H)
            cur = o1
        if d['os'] == 'x':
            s.box(cur, d['a1'], d['t0'], d['t1'], 0, W.H)
        else:
            s.box(d['t0'], d['t1'], cur, d['a1'], 0, W.H)
        s.obiekt(d['nazwa'], M['sciana'], kol)


def komorki(pokoj):
    xs, ys = set(), set()
    for _, x0, x1, y0, y1 in W.POKOJE[pokoj]['prostokaty']:
        xs |= {x0, x1}
        ys |= {y0, y1}
    xs, ys = sorted(xs), sorted(ys)
    out = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if W.w_pokoju(pokoj, cx, cy) and not any(
                    s < 0 and x0 < cx < x1 and y0 < cy < y1 for s, x0, x1, y0, y1 in W.POKOJE[pokoj]['prostokaty']):
                out.append((xs[i], xs[i + 1], ys[j], ys[j + 1]))
    return out


def srodek_pokoju(pokoj):
    kom = komorki(pokoj)
    duza = max(kom, key=lambda k: (k[1] - k[0]) * (k[3] - k[2]))
    return (duza[0] + duza[1]) / 2, (duza[2] + duza[3]) / 2


def podlogi(kol, kol_sufit):
    for p in W.POKOJE:
        s = L.Siatka()
        for (x0, x1, y0, y1) in komorki(p):
            s.box(x0, x1, y0, y1, -0.06, 0.0)
        s.obiekt('Podloga_' + p, M['podloga_laz' if p == 'lazienka' else 'podloga'], kol)
    s = L.Siatka()
    for d in W.SCIANY_Z_OTWORAMI:
        for (_, o0, o1, z0, z1) in d['otwory']:
            if z0 > 0.01:
                continue
            if d['os'] == 'x':
                s.box(o0, o1, d['t0'], d['t1'], -0.06, 0.0)
            else:
                s.box(d['t0'], d['t1'], o0, o1, -0.06, 0.0)
    s.obiekt('Podloga_progi', M['podloga'], kol)
    s = L.Siatka()
    s.box(W.X['zach'] - W.T_ZEW, W.X['wsch'] + W.T_ZEW, -W.T_ZEW, W.Y['pln'] + W.T_ZEW, W.H, W.H + 0.20)
    s.obiekt('Sufit', M['sufit'], kol_sufit)


def okna(kol):
    fr, gl = L.Siatka(), L.Siatka()
    FI, FO = W.Y['pln'] + 0.08, W.Y['pln'] + 0.15
    t = 0.065

    def okno(x0, x1, z0, z1, slupki=(), poprzeczki=()):
        fr.box(x0, x0 + t, FI, FO, z0, z1)
        fr.box(x1 - t, x1, FI, FO, z0, z1)
        fr.box(x0 + t, x1 - t, FI, FO, z1 - t, z1)
        fr.box(x0 + t, x1 - t, FI, FO, z0, z0 + t)
        for c in slupki:
            fr.box(c - 0.045, c + 0.045, FI, FO, z0 + t, z1 - t)
        for c in poprzeczki:
            fr.box(x0 + t, x1 - t, FI, FO, c - 0.035, c + 0.035)
        gl.box(x0 + t, x1 - t, FI + 0.03, FI + 0.045, z0 + t, z1 - t)

    okno(0.50, 2.30, 0.0, W.H_BALKON, slupki=(1.40,))
    okno(-2.25, -0.80, 0.86, 2.41, slupki=(-1.525,))
    fr.box(-2.27, -0.78, W.Y['pln'] - 0.02, FI, 0.84, 0.86)
    fr.obiekt('Okna_ramy', M['rama'], kol)
    gl.obiekt('Okna_szyby', M['szklo'], kol)
    d = L.Siatka()
    d.box(-0.98, 0.02, -0.12, -0.05, 0.0, W.H_WEJSCIE)
    d.obiekt('Drzwi_wejsciowe_skrzydlo', M['drzwi_rzut'], kol)


def grzejniki(kol):
    for nazwa, g in W.GRZEJNIKI.items():
        s = L.Siatka()
        gap, gl = 0.05, 0.10 if g['typ'] == 'plytowy' else 0.03
        b0 = g['lico'] + g['kier'] * gap
        b1 = b0 + g['kier'] * gl
        if g['typ'] == 'drabinka':
            b1 = b0 + g['kier'] * 0.03
            if g['sciana'] == 'y':
                s.box(g['od'], g['od'] + 0.03, b0, b1, g['z0'], g['z1'])
                s.box(g['do'] - 0.03, g['do'], b0, b1, g['z0'], g['z1'])
                z = g['z0'] + 0.04
                while z < g['z1'] - 0.04:
                    s.box(g['od'] + 0.03, g['do'] - 0.03, b0 + g['kier'] * 0.005, b1 - g['kier'] * 0.005, z, z + 0.02)
                    z += 0.045
            else:
                s.box(b0, b1, g['od'], g['od'] + 0.03, g['z0'], g['z1'])
                s.box(b0, b1, g['do'] - 0.03, g['do'], g['z0'], g['z1'])
                z = g['z0'] + 0.04
                while z < g['z1'] - 0.04:
                    s.box(b0 + g['kier'] * 0.005, b1 - g['kier'] * 0.005, g['od'] + 0.03, g['do'] - 0.03, z, z + 0.02)
                    z += 0.045
        elif g['sciana'] == 'x':
            s.box(b0, b1, g['od'], g['do'], g['z0'], g['z1'])
        else:
            s.box(g['od'], g['do'], b0, b1, g['z0'], g['z1'])
        s.obiekt(nazwa, M['grzejnik'], kol)


def znacznik(s_by_typ, p):
    x, y, z = W.punkt_xyz(p)
    typ = p['typ']
    if typ == 'odplyw_podloga':
        s = s_by_typ['odplyw']
        s.box(x - 0.06, x + 0.06, y - 0.06, y + 0.06, 0.0, 0.004)
        return
    n = Vector((p['kier'], 0, 0)) if p['sciana'] == 'x' else Vector((0, p['kier'], 0))
    t = Vector((0, 1, 0)) if p['sciana'] == 'x' else Vector((1, 0, 0))
    c = Vector((x, y, z))

    def plyta(kl, w, h, d):
        a = c - t * w / 2 - Vector((0, 0, h / 2))
        b = c + t * w / 2 + Vector((0, 0, h / 2)) + n * d
        s_by_typ[kl].box(a.x, b.x, a.y, b.y, a.z, b.z)

    if typ in ('gniazdko', 'wlacznik'):
        plyta(typ, 0.08, 0.08, 0.015)
    elif typ in ('woda_c', 'woda_z'):
        s_by_typ[typ].cyl_os(c, c + n * 0.05, 0.016)
    elif typ == 'odplyw':
        s_by_typ['odplyw'].cyl_os(c, c + n * 0.025, 0.025)
    elif typ == 'odplyw_wc':
        s_by_typ['odplyw'].cyl_os(c, c + n * 0.03, 0.055)
    elif typ == 'wentylacja':
        plyta('wentylacja', 0.15, 0.15, 0.012)
    elif typ == 'swiatlo':
        plyta('swiatlo', 0.06, 0.06, 0.03)
    elif typ == 'domofon':
        plyta('domofon', 0.10, 0.20, 0.03)
    elif typ in ('skrzynka', 'puszka_tv'):
        plyta(typ, p['szer'], p['wys'], 0.02)


def instalacje(kol):
    s_by_typ = {k: L.Siatka() for k in ('gniazdko', 'wlacznik', 'woda_c', 'woda_z', 'odplyw', 'wentylacja', 'swiatlo', 'domofon', 'skrzynka', 'puszka_tv')}
    for p in W.PUNKTY:
        znacznik(s_by_typ, p)
    for (x, y) in W.SUFIT.values():
        s_by_typ['swiatlo'].cyl(x, y, 0.05, W.H - 0.02, W.H, n=20)
        s_by_typ['swiatlo'].box(x - 0.004, x + 0.004, y - 0.004, y + 0.004, W.H - 0.25, W.H)
    for k, s in s_by_typ.items():
        s.obiekt('Instalacje_' + k, M[k], kol)


def rzut(kol):
    lin = L.Siatka()
    n = (0, 0, 1)
    z = 0.006
    txt, wym = M['txt'], M['wym']
    U, V = (1, 0, 0), (0, 1, 0)
    licznik = [0]

    def wm(x0, y0, x1, y1, przes, et, roz=0.085):
        licznik[0] += 1
        L.wymiar(lin, f'Rz_wym_{licznik[0]:03d}', (x0, y0, z), (x1, y1, z), n, przes, et, wym, kol, rozmiar=roz)

    yS = -0.55
    for (a, b, e) in ((-2.96, -1.23, '173'), (-1.13, -0.98, '15'), (-0.98, 0.02, '100 wejście'), (0.02, 0.77, '75'),
                      (0.77, 1.71, '94 szacht'), (1.71, 3.23, '152')):
        wm(a, yS, b, yS, 0, e, 0.075)
    wm(-1.13, -0.95, 3.23, -0.95, 0, '436')
    yN = 7.55
    for (a, b, e) in ((-2.96, -2.25, '71'), (-2.25, -0.80, '145 okno'), (-0.80, -0.10, '70'),
                      (0.0, 0.50, '50'), (0.50, 2.30, '180 balkon'), (2.30, 2.67, '37'), (2.67, 3.23, '56')):
        wm(a, yN, b, yN, 0, e, 0.075)
    wm(-2.96, 7.95, -0.10, 7.95, 0, '286', 0.10)
    wm(0.0, 7.95, 3.23, 7.95, 0, '323', 0.10)
    xW = -3.65
    wm(xW, 0.0, xW, 2.88, 0, '288')
    wm(xW, 2.96, xW, 6.94, 0, '398')
    xE = 3.95
    for (a, b, e) in ((0.0, 2.08, '208'), (2.08, 2.93, '85'), (2.93, 6.94, '401 (394+7)')):
        wm(xE, a, xE, b, 0, e)
    for (a, b, e) in ((2.78, 3.56, '78'), (3.56, 4.46, '90 drzwi'), (4.46, 6.94, '248')):
        wm(0.42, a, 0.42, b, 0, e, 0.075)
    wm(0.75, 2.78, 0.75, 6.94, 0, '416')
    wm(-1.13, 2.45, 0.0, 2.45, 0, '113', 0.075)
    wm(-0.80, 0.0, -0.80, 2.78, 0, '278', 0.075)
    for (a, b, e) in ((0.0, 1.14, '114'), (1.14, 2.04, '90 drzwi'), (2.04, 2.88, '84')):
        wm(-1.48, a, -1.48, b, 0, e, 0.075)
    wm(-2.96, 0.85, -2.49, 0.85, 0, '47', 0.07)
    wm(-2.30, 0.0, -2.30, 0.64, 0, '64', 0.07)
    wm(0.77, 0.90, 1.71, 0.90, 0, '94', 0.075)
    wm(0.55, 0.0, 0.55, 0.64, 0, '64', 0.07)
    wm(2.77, 0.45, 3.23, 0.45, 0, '46', 0.07)
    wm(2.40, 6.67, 2.40, 6.94, 0, '27', 0.07)
    wm(0.0, 3.95, 3.23, 3.95, 0, '323')
    wm(-2.96, 3.45, -0.10, 3.45, 0, '286')
    wm(-2.55, 2.96, -2.55, 6.94, 0, '398', 0.085)
    wm(-2.96, 6.55, -2.76, 6.55, 0, '20', 0.065)
    wm(-2.76, 6.55, -2.31, 6.55, 0, '45 grz.', 0.065)
    wm(2.50, 4.90, 2.50, 6.30, 0, 'grzejnik 140', 0.07)
    wm(2.50, 6.30, 2.50, 6.67, 0, '37', 0.065)
    for nazwa, (x0, x1, y0, y1), z0 in W.PODCIAGI:
        y = y0
        while y < y1 - 1e-3:
            L.pasek(lin, (x0, y, z), (x0, min(y + 0.12, y1), z), n, 0.012)
            y += 0.20
    L.tekst('Rz_podciag', f'podciąg 46 cm, spód {round(W.Z_PODCIAG * 100)} cm', (W.X['podciag0'] - 0.06, 3.35, z), (0, 1, 0), (-1, 0, 0), n, 0.07, txt, kol)

    for p, d in W.POKOJE.items():
        cx, cy = srodek_pokoju(p)
        cx, cy, roz = {'salon': (1.55, 4.75, 0.15), 'przedpokoj': (-0.50, 2.05, 0.11), 'lazienka': (-1.95, 2.35, 0.14),
                       'sypialnia': (-1.45, 5.70, 0.16)}[p]
        L.tekst('Rz_nazwa_' + p, d['etykieta'], (cx, cy + 0.12, z), U, V, n, roz, txt, kol, bold=True)
        L.tekst('Rz_pole_' + p, f'{W.pole(p):.2f} m²'.replace('.', ','), (cx, cy - 0.10, z), U, V, n, roz * 0.8, txt, kol)

    for nazwa, d in W.DRZWI.items():
        r = d['skrzydlo']
        if d['os'] == 'x':
            hx, hy = d['zawias'], d['sciana']
            kier_sk = -1 if abs(d['zawias'] - d['do']) < 1e-6 else +1
            p_otw = (hx, hy + d['do_wnetrza'] * r)
            p_zam = (hx + kier_sk * r, hy)
        else:
            hx, hy = d['sciana'], d['zawias']
            kier_sk = -1 if abs(d['zawias'] - d['do']) < 1e-6 else +1
            p_otw = (hx + d['do_wnetrza'] * r, hy)
            p_zam = (hx, hy + kier_sk * r)
        L.pasek(lin, (hx, hy, z), (p_otw[0], p_otw[1], z), n, 0.02)
        a0 = math.atan2(p_zam[1] - hy, p_zam[0] - hx)
        a1 = math.atan2(p_otw[1] - hy, p_otw[0] - hx)
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        prev = None
        for i in range(25):
            a = a0 + da * i / 24
            q = (hx + r * math.cos(a), hy + r * math.sin(a), z)
            if prev:
                L.pasek(lin, prev, q, n, 0.006)
            prev = q
    lin.obiekt('Rz_linie', wym, kol)

    sym = {k: L.Siatka() for k in KOLORY}
    for p in W.PUNKTY:
        x, y, _ = W.punkt_xyz(p)
        if p['typ'] == 'odplyw_podloga':
            cx, cy = x, y
        elif p['sciana'] == 'x':
            cx, cy = x + p['kier'] * 0.07, y
        else:
            cx, cy = x, y + p['kier'] * 0.07
        kl = 'odplyw' if p['typ'].startswith('odplyw') else p['typ']
        sym[kl].cyl(cx, cy, 0.035, z, z + 0.002, n=16)
        if p['sciana'] == 'x' if p['typ'] != 'odplyw_podloga' else False:
            tx, ty = cx + p['kier'] * 0.10, cy
            ax = 'LEFT' if p['kier'] > 0 else 'RIGHT'
        elif p['typ'] == 'odplyw_podloga':
            tx, ty, ax = cx + 0.06, cy - 0.10, 'LEFT'
        else:
            tx, ty = cx, cy + p['kier'] * 0.09
            ax = 'CENTER'
        L.tekst('Rz_id_' + p['id'], p['id'], (tx, ty, z), U, V, n, 0.06, txt, kol, align_x=ax)
    for (nm, (x, y)) in W.SUFIT.items():
        sym['swiatlo'].cyl(x, y, 0.05, z, z + 0.002, n=20)
    for k, s in sym.items():
        s.obiekt('Rz_sym_' + k, M[k], kol)

    L.tekst('Rz_tytul', 'Mieszkanie nr 98 – rzut z wymiarami rzeczywistymi (cm)', (-3.6, -1.45, z), U, V, n, 0.17, M['tytul'], kol, align_x='LEFT', bold=True)
    L.tekst('Rz_tytul2', 'wysokość pomieszczeń 257 cm · pomiar 12.2026 · podciąg 46 cm wzdłuż ściany wsch. od 230 cm · punkty instalacji: legenda i widoki ścian',
            (-3.6, -1.72, z), U, V, n, 0.10, txt, kol, align_x='LEFT')
    leg = [('gniazdko', 'gniazdko'), ('wlacznik', 'włącznik'), ('woda_c', 'woda ciepła'), ('woda_z', 'woda zimna'),
           ('odplyw', 'odpływ / kanalizacja'), ('wentylacja', 'wentylacja'), ('swiatlo', 'wypust światła'),
           ('domofon', 'domofon'), ('skrzynka', 'skrzynka elektr./smart home'), ('puszka_tv', 'puszka TV'),
           ('grzejnik_rzut', 'grzejnik')]
    sl = L.Siatka()
    for i, (k, opis) in enumerate(leg):
        col, row = i % 4, i // 4
        x0, y0 = -3.6 + col * 1.95, -2.05 - row * 0.24
        s2 = L.Siatka()
        s2.box(x0, x0 + 0.12, y0 - 0.06, y0 + 0.06, z, z + 0.002)
        s2.obiekt(f'Rz_leg_{k}', M[k], kol)
        L.tekst(f'Rz_leg_t_{k}', opis, (x0 + 0.18, y0, z), U, V, n, 0.085, txt, kol, align_x='LEFT')
    for nazwa, g in W.GRZEJNIKI.items():
        s = L.Siatka()
        if g['sciana'] == 'x':
            s.box(g['lico'] + g['kier'] * 0.04, g['lico'] + g['kier'] * 0.15, g['od'], g['do'], z, z + 0.003)
        else:
            s.box(g['od'], g['do'], g['lico'] + g['kier'] * 0.04, g['lico'] + g['kier'] * 0.15, z, z + 0.003)
        s.obiekt('Rz_' + nazwa, M['grzejnik_rzut'], kol)


ELEWACJE = [
    ('K1', 'Aneks – ściana południowa (płyta, okap)', 'y', 0.0, +1, W.X['szacht1'], W.X['wsch'], 0.70),
    ('K2', 'Aneks – ściana wschodnia (zlew), do pilastra', 'x', W.X['wsch'], -1, 0.0, W.Y['pilaster0'], 0.70),
    ('K3', 'Szacht kuchenny – ściana od pokoju', 'y', W.Y['szacht1'], +1, W.X['szacht0'], W.X['szacht1'], 0.40),
    ('S1', 'Pokój – ściana zachodnia (TV, drzwi do sypialni)', 'x', W.X['sal0'], +1, W.Y['hol1'], W.Y['pln'], 0.40),
    ('S2', 'Pokój – ściana z drzwiami balkonowymi', 'y', W.Y['pln'], -1, W.X['sal0'], W.X['wsch'], 0.40),
    ('S3', 'Pokój – ściana wschodnia (grzejnik, podciąg)', 'x', W.X['wsch'], -1, W.Y['pilaster1'], W.Y['pln'], 0.60),
    ('P1', 'Przedpokój – ściana z drzwiami łazienki (rozdzielnica)', 'x', W.X['hol0'], +1, 0.0, W.Y['hol1'], 0.40),
    ('P2', 'Przedpokój + aneks – ściana z drzwiami wejściowymi', 'y', 0.0, +1, W.X['hol0'], W.X['wsch'], 0.80),
    ('L1', 'Łazienka – ściana zachodnia (umywalka, wanna, szacht)', 'x', W.X['zach'], +1, 0.0, W.Y['laz1'], 0.55),
    ('L2', 'Łazienka – ściana południowa (WC, pralka)', 'y', 0.0, +1, W.X['zach'], W.X['laz1'], 0.70),
    ('L3', 'Łazienka – ściana z drzwiami (grzejnik)', 'x', W.X['laz1'], -1, 0.0, W.Y['laz1'], 0.40),
    ('L4', 'Łazienka – ściana północna (wanna)', 'y', W.Y['laz1'], -1, W.X['zach'], W.X['laz1'], 0.40),
    ('B1', 'Sypialnia – ściana z oknem', 'y', W.Y['pln'], -1, W.X['zach'], W.X['syp1'], 0.40),
    ('B2', 'Sypialnia – ściana zachodnia (gniazdko)', 'x', W.X['zach'], +1, W.Y['syp0'], W.Y['pln'], 0.40),
    ('B3', 'Sypialnia – ściana z drzwiami', 'x', W.X['syp1'], -1, W.Y['syp0'], W.Y['pln'], 0.40),
]


DODATKOWE_PODZIALY = {'P2': [W.X['szacht0'], W.X['szacht1']], 'L1': [W.Y['szacht1']],
                      'L2': [W.X['szacht_laz1']], 'S3': [W.Y['slup0']], 'S2': [W.X['slup0']]}


def os_prawa(plaszcz, kier):
    return Vector((0, kier, 0)) if plaszcz == 'x' else Vector((-kier, 0, 0))


def elewacje(kol_root):
    for (eid, tytul, pl, lico, kier, a0, a1, glab) in ELEWACJE:
        kol = L.kolekcja('Elew_' + eid, kol_root)
        nrm = Vector((kier, 0, 0)) if pl == 'x' else Vector((0, kier, 0))
        r = os_prawa(pl, kier)
        lewy = a0 if (r.y if pl == 'x' else r.x) > 0 else a1
        znak = 1 if (r.y if pl == 'x' else r.x) > 0 else -1
        plas = glab - 0.05
        kt = max(a1 - a0 + 1.0, (W.H + 1.2) * 1.6) / ((W.H + 1.2) * 1.6)

        def P(a, z, d=plas):
            if pl == 'x':
                return Vector((lico + kier * d, a, z))
            return Vector((a, lico + kier * d, z))

        lin = L.Siatka()
        txt, wym = M['txt'], M['wym']
        cnt = [0]

        def wm(pa, pb, przes, et, roz=0.075):
            cnt[0] += 1
            L.wymiar(lin, f'E{eid}_w{cnt[0]:03d}', pa, pb, nrm, przes, et, wym, kol, rozmiar=roz)

        def odl(a):
            return round(abs(a - lewy) * 100)

        brk = {a0, a1} | set(DODATKOWE_PODZIALY.get(eid, []))
        otw = []
        for d in W.SCIANY_Z_OTWORAMI:
            if (pl == 'y' and d['os'] == 'x') or (pl == 'x' and d['os'] == 'y'):
                if abs(d['t0'] - lico) < 0.02 or abs(d['t1'] - lico) < 0.02:
                    for (nm, o0, o1, z0, z1) in d['otwory']:
                        if o1 > a0 + 1e-3 and o0 < a1 - 1e-3:
                            otw.append((nm, o0, o1, z0, z1))
                            brk |= {o0, o1}
        grz = []
        for nm, g in W.GRZEJNIKI.items():
            if g['sciana'] == pl and abs(g['lico'] - lico) < 0.02 and g['kier'] == kier:
                grz.append((nm, g))
                brk |= {g['od'], g['do']}
        brk = sorted(b for b in brk if a0 - 1e-6 <= b <= a1 + 1e-6)
        for i in range(len(brk) - 1):
            if brk[i + 1] - brk[i] > 0.015:
                wm(P(brk[i], -0.22), P(brk[i + 1], -0.22), 0, str(round((brk[i + 1] - brk[i]) * 100)))
        if len(brk) > 2:
            wm(P(a0, -0.48), P(a1, -0.48), 0, str(round((a1 - a0) * 100)), 0.085)
        mk = L.Siatka()
        for (m0, m1) in ((a0 - 30.0, a0 - 0.12), (a1 + 0.12, a1 + 30.0)):
            q0, q1 = P(m0, -3.0, plas - 0.02), P(m1, W.H + 0.06, plas - 0.02)
            mk.box(min(q0.x, q1.x), max(q0.x, q1.x) + (0.001 if pl == 'x' else 0), min(q0.y, q1.y), max(q0.y, q1.y) + (0.001 if pl == 'y' else 0), q0.z, q1.z)
        q0, q1 = P(a0 - 30.0, W.H + 0.06, plas - 0.02), P(a1 + 30.0, W.H + 30.0, plas - 0.02)
        mk.box(min(q0.x, q1.x), max(q0.x, q1.x) + (0.001 if pl == 'x' else 0), min(q0.y, q1.y), max(q0.y, q1.y) + (0.001 if pl == 'y' else 0), q0.z, q1.z)
        mk.obiekt(f'E{eid}_maska', M['maska'], kol)
        for (za, zb_, aa, ab) in ((0.0, 0.0, a0, a1), (W.H, W.H, a0, a1), (0.0, W.H, a0, a0), (0.0, W.H, a1, a1)):
            L.pasek(lin, P(aa, za, plas - 0.01), P(ab, zb_, plas - 0.01), nrm, 0.012)
        for (nm, o0, o1, z0, z1) in otw:
            for (za, zb_, aa, ab) in ((z0, z0, o0, o1), (z1, z1, o0, o1), (z0, z1, o0, o0), (z0, z1, o1, o1)):
                L.pasek(lin, P(aa, za, plas - 0.01), P(ab, zb_, plas - 0.01), nrm, 0.008)
        for (nm, g) in grz:
            for (za, zb_, aa, ab) in ((g['z0'], g['z0'], g['od'], g['do']), (g['z1'], g['z1'], g['od'], g['do']),
                                     (g['z0'], g['z1'], g['od'], g['od']), (g['z0'], g['z1'], g['do'], g['do'])):
                L.pasek(lin, P(aa, za, plas - 0.01), P(ab, zb_, plas - 0.01), nrm, 0.006)
        for pi, (nm_p, (px0, px1, py0, py1), pz) in enumerate(W.PODCIAGI):
            if pl == 'x':
                if abs(px1 - lico) > 0.02 and abs(px0 - lico) > 0.02:
                    continue
                b0, b1 = max(a0, py0), min(a1, py1)
            else:
                if not (py0 - 0.02 <= lico <= py1 + 0.02):
                    continue
                b0, b1 = max(a0, px0), min(a1, px1)
            if b1 - b0 < 0.02:
                continue
            for (za, zb_, aa, ab) in ((pz, pz, b0, b1), (pz, W.H, b0, b0), (pz, W.H, b1, b1)):
                L.pasek(lin, P(aa, za, plas - 0.01), P(ab, zb_, plas - 0.01), nrm, 0.008)
            L.tekst(f'E{eid}_podciag{pi}', f'podciąg, spód {round(pz * 100)}', P((b0 + b1) / 2, pz - 0.09, plas + 0.01), r, Vector((0, 0, 1)), nrm, 0.062 * kt, txt, kol)
        for (nm, o0, o1, z0, z1) in otw:
            xa = max(o0, o1) if znak > 0 else min(o0, o1)
            xa = xa - znak * 0.12
            if z0 > 0.01:
                wm(P(xa, 0.0), P(xa, z0), 0, str(round(z0 * 100)))
            wm(P(xa, z0), P(xa, z1), 0, str(round(z1 * 100)) if z0 < 0.01 else str(round((z1 - z0) * 100)))
        for (nm, g) in grz:
            xa = (g['do'] if znak > 0 else g['od']) + znak * 0.10
            wm(P(xa, 0.0), P(xa, g['z0']), 0, str(round(g['z0'] * 100)))
            wm(P(xa, g['z0']), P(xa, g['z1']), 0, str(round((g['z1'] - g['z0']) * 100)))
        xh = (a1 if znak > 0 else a0) + 0.25 * (1 if (a1 if znak > 0 else a0) == a1 else -1)
        wm(P(xh, 0.0), P(xh, W.H), 0, '257')

        pts = []
        for p in W.PUNKTY:
            if p['typ'] == 'odplyw_podloga' or p['sciana'] != pl or p['kier'] != kier:
                continue
            if not (min(lico, lico + kier * glab) - 0.01 <= p['lico'] <= max(lico, lico + kier * glab) + 0.01):
                continue
            if not (a0 - 0.01 <= p['poz'] <= a1 + 0.01):
                continue
            pts.append(p)
        grupy = []
        for p in sorted(pts, key=lambda q: (q['poz'], q['z'])):
            for gr in grupy:
                if abs(gr[0]['poz'] - p['poz']) < 0.22 and abs(gr[0]['z'] - p['z']) < 0.35:
                    gr.append(p)
                    break
            else:
                grupy.append([p])
        for gi, gr in enumerate(grupy):
            linie = [f"{q['id']}: x {odl(q['poz'])} · h {round(q['z'] * 100)}" for q in gr]
            ref = gr[0]
            zt = max(q['z'] for q in gr) + 0.10 * kt + 0.085 * kt * (len(linie) - 1)
            if zt > W.H - 0.1:
                zt = min(q['z'] for q in gr) - 0.12
            base = P(ref['poz'], zt, plas + 0.01)
            for li, s in enumerate(linie):
                pos = base - Vector((0, 0, 0.085 * kt * li))
                L.tekst(f'E{eid}_pt{gi}_{li}', s, pos, r, Vector((0, 0, 1)), nrm, 0.062 * kt, txt, kol, align_x='CENTER')
            cmin = min(q['z'] for q in gr)
            for q in gr:
                pa = P(q['poz'], 0.0, plas)
                pb = P(q['poz'], q['z'], plas)
                L.pasek(lin, pa, pb, nrm, 0.0022)
        L.tekst(f'E{eid}_tytul', tytul, P((a0 + a1) / 2, W.H + 0.25), r, Vector((0, 0, 1)), nrm, 0.13, M['tytul'], kol, bold=True)
        L.tekst(f'E{eid}_tytul2', 'widok z wnętrza · x = odległość od lewego narożnika · h = wysokość osi nad posadzką (cm)',
                P((a0 + a1) / 2, W.H + 0.09), r, Vector((0, 0, 1)), nrm, 0.07, txt, kol)
        lin.obiekt(f'E{eid}_linie', wym, kol)
        kol.hide_render = True
        kol.hide_viewport = True


def kamery():
    sc = bpy.context.scene
    kol = L.kolekcja('Kamery')

    def cam(nazwa, loc, rot, ortho=None, lens=24, clip=(0.05, 100.0)):
        cd = bpy.data.cameras.new(nazwa)
        if ortho:
            cd.type = 'ORTHO'
            cd.ortho_scale = ortho
        else:
            cd.lens = lens
        cd.clip_start, cd.clip_end = clip
        ob = bpy.data.objects.new(nazwa, cd)
        ob.location = loc
        ob.rotation_euler = rot
        kol.objects.link(ob)
        return ob

    cam('Kam_rzut', (0.15, 3.05, 20.0), (0, 0, 0), ortho=11.2, clip=(1.0, 30.0))
    for (eid, tytul, pl, lico, kier, a0, a1, glab) in ELEWACJE:
        dl = a1 - a0
        sr = (a0 + a1) / 2
        szer = max(dl + 1.0, (W.H + 1.2) * 1.6)
        if pl == 'x':
            loc = (lico + kier * glab, sr, W.H / 2 + 0.05)
            rot = (math.pi / 2, 0, math.pi / 2 if kier > 0 else -math.pi / 2)
        else:
            loc = (sr, lico + kier * glab, W.H / 2 + 0.05)
            rot = (math.pi / 2, 0, math.pi if kier > 0 else 0)
        cam('Kam_elew_' + eid, loc, rot, ortho=szer, clip=(0.001, glab + 0.45))
    def patrz(nazwa, poz, cel, lens):
        d = Vector(cel) - Vector(poz)
        d.normalize()
        cam(nazwa, poz, (math.acos(max(-1.0, min(1.0, -d.z))), 0, math.atan2(-d.x, d.y)), lens=lens)

    sr = (0.26, 3.47, 0.4)
    for nazwa, sx, sy in (('Kam_3D_pd_zach', -1, -1), ('Kam_3D_pd_wsch', 1, -1), ('Kam_3D_pn_wsch', 1, 1), ('Kam_3D_pn_zach', -1, 1)):
        patrz(nazwa, (sr[0] + sx * 5.4, sr[1] + sy * 6.2, 7.6), sr, 30)
    patrz('Kam_3D_lazienka', (-1.05, 3.35, 4.1), (-2.30, 0.85, 0.55), 18)
    patrz('Kam_3D_kuchnia', (0.45, 3.85, 3.1), (2.65, 0.70, 0.85), 19)

def main():
    sc = L.wyczysc_scene()
    materialy()
    kol_bud = L.kolekcja('V2_Budynek')
    sciany(L.kolekcja('V2_Sciany', kol_bud))
    podlogi(L.kolekcja('V2_Podlogi', kol_bud), L.kolekcja('V2_Sufit', kol_bud))
    okna(L.kolekcja('V2_Okna_drzwi', kol_bud))
    grzejniki(L.kolekcja('V2_Grzejniki', kol_bud))
    instalacje(L.kolekcja('V2_Instalacje', kol_bud))
    kw = L.kolekcja('V2_Wymiary')
    kr = L.kolekcja('Rzut_wymiary', kw)
    rzut(kr)
    elewacje(kw)
    kamery()
    sc.render.engine = 'BLENDER_WORKBENCH'
    bpy.ops.wm.save_as_mainfile(filepath=PLIK)
    print('ZAPISANO', PLIK)


main()
