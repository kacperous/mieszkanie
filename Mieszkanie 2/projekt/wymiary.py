H = 2.57
H_DRZWI = 2.05
H_WEJSCIE = 2.09
H_BALKON = 2.19
T_ZEW = 0.25
T_DZ = 0.10

X = dict(
    zach=-2.96, laz1=-1.23, hol0=-1.13, syp1=-0.10, sal0=0.0, wsch=3.23,
    szacht0=0.77, szacht1=1.71, szacht_laz1=-2.49,
    podciag0=2.77, slup0=2.67,
)
Y = dict(
    pld=0.0, pln=6.94, hol1=2.78, laz1=2.88, syp0=2.96,
    szacht1=0.64, pilaster0=2.08, pilaster1=2.93, slup0=6.67,
)
Z_PODCIAG = 2.30

BRYLY = [
    ('Sciana_zach', (X['zach'] - T_ZEW, X['zach'], 0.0, Y['pln'])),
    ('Sciana_wsch', (X['wsch'], X['wsch'] + T_ZEW, 0.0, Y['pln'])),
    ('Sciana_lazienka_sypialnia', (X['zach'], X['laz1'], Y['laz1'], Y['syp0'])),
    ('Sciana_przedpokoj_sypialnia', (X['laz1'], X['sal0'], Y['hol1'], Y['syp0'])),
    ('Szacht_kuchnia', (X['szacht0'], X['szacht1'], Y['pld'], Y['szacht1'])),
    ('Szacht_lazienka', (X['zach'], X['szacht_laz1'], Y['pld'], Y['szacht1'])),
    ('Pilaster_kuchnia', (X['podciag0'], X['wsch'], Y['pilaster0'], Y['pilaster1'])),
    ('Slup_salon', (X['slup0'], X['wsch'], Y['slup0'], Y['pln'])),
]

PODCIAGI = [
    ('Podciag_wsch_1', (X['podciag0'], X['wsch'], Y['pld'], Y['pilaster0']), Z_PODCIAG),
    ('Podciag_wsch_2', (X['podciag0'], X['wsch'], Y['pilaster1'], Y['slup0']), Z_PODCIAG),
]

SCIANY_Z_OTWORAMI = [
    dict(nazwa='Sciana_pld', os='x', a0=X['zach'] - T_ZEW, a1=X['wsch'] + T_ZEW, t0=-T_ZEW, t1=0.0,
         otwory=[('Drzwi_wejsciowe', -0.98, 0.02, 0.0, H_WEJSCIE)]),
    dict(nazwa='Sciana_pln', os='x', a0=X['zach'] - T_ZEW, a1=X['wsch'] + T_ZEW, t0=Y['pln'], t1=Y['pln'] + T_ZEW,
         otwory=[('Okno_sypialnia', -2.25, -0.80, 0.86, 2.41),
                 ('Drzwi_balkon', 0.50, 2.30, 0.0, H_BALKON)]),
    dict(nazwa='Sciana_przedpokoj_lazienka', os='y', a0=0.0, a1=Y['hol1'], t0=X['laz1'], t1=X['hol0'],
         otwory=[('Drzwi_lazienka', 1.14, 2.04, 0.0, H_DRZWI)]),
    dict(nazwa='Sciana_salon_sypialnia', os='y', a0=Y['syp0'], a1=Y['pln'], t0=X['syp1'], t1=X['sal0'],
         otwory=[('Drzwi_sypialnia', 3.56, 4.46, 0.0, H_DRZWI)]),
]

DRZWI = {
    'Drzwi_wejsciowe': dict(os='x', sciana=0.0, od=-0.98, do=0.02, zawias=0.02, do_wnetrza=+1, skrzydlo=0.89),
    'Drzwi_lazienka': dict(os='y', sciana=X['laz1'], od=1.14, do=2.04, zawias=1.14, do_wnetrza=-1, skrzydlo=0.80),
    'Drzwi_sypialnia': dict(os='y', sciana=X['syp1'], od=3.56, do=4.46, zawias=3.56, do_wnetrza=-1, skrzydlo=0.80),
    'Drzwi_balkon': dict(os='x', sciana=Y['pln'], od=1.40, do=2.30, zawias=2.30, do_wnetrza=-1, skrzydlo=0.84),
}

POKOJE = {
    'salon': dict(etykieta='Pokój dzienny z aneksem', prostokaty=[
        (+1, X['sal0'], X['wsch'], 0.0, Y['pln']),
        (-1, X['szacht0'], X['szacht1'], 0.0, Y['szacht1']),
        (-1, X['podciag0'], X['wsch'], Y['pilaster0'], Y['pilaster1']),
        (-1, X['slup0'], X['wsch'], Y['slup0'], Y['pln'])]),
    'przedpokoj': dict(etykieta='Przedpokój', prostokaty=[(+1, X['hol0'], X['sal0'], 0.0, Y['hol1'])]),
    'lazienka': dict(etykieta='Łazienka', prostokaty=[
        (+1, X['zach'], X['laz1'], 0.0, Y['laz1']),
        (-1, X['zach'], X['szacht_laz1'], 0.0, Y['szacht1'])]),
    'sypialnia': dict(etykieta='Sypialnia', prostokaty=[(+1, X['zach'], X['syp1'], Y['syp0'], Y['pln'])]),
}

GRZEJNIKI = {
    'Grzejnik_salon': dict(sciana='x', lico=X['wsch'], kier=-1, od=4.90, do=6.30, z0=0.15, z1=0.75, typ='plytowy'),
    'Grzejnik_sypialnia': dict(sciana='y', lico=Y['pln'], kier=-1, od=-2.76, do=-2.31, z0=0.15, z1=0.75, typ='plytowy'),
    'Grzejnik_lazienka': dict(sciana='x', lico=X['laz1'], kier=-1, od=0.17, do=0.64, z0=0.90, z1=2.05, typ='drabinka'),
}

PUNKTY = [
    dict(id='K1', pokoj='salon', typ='gniazdko', sciana='y', lico=0.0, kier=+1, poz=X['wsch'] - 0.19, z=1.12, opis='gniazdko nad blatem, 19 od narożnika', pewnosc='ok'),
    dict(id='K2', pokoj='salon', typ='puszka_tv', sciana='y', lico=0.0, kier=+1, poz=X['szacht1'] + 0.30, z=0.52, szer=0.12, wys=0.12, opis='puszka (płyta/piekarnik) 30 od szachtu, 52 nad posadzką', pewnosc='ok'),
    dict(id='K3', pokoj='salon', typ='wentylacja', sciana='y', lico=0.0, kier=+1, poz=X['szacht1'] + 0.11, z=H - 0.42, opis='wentylacja 20×20 przy szachcie, 42 pod sufitem', pewnosc='ok'),
    dict(id='K4', pokoj='salon', typ='gniazdko', sciana='y', lico=0.0, kier=+1, poz=X['szacht1'] + 0.14, z=2.05, opis='gniazdko okapu, 14 od szachtu', pewnosc='z≈'),
    dict(id='K5', pokoj='salon', typ='gniazdko', sciana='y', lico=Y['szacht1'], kier=+1, poz=X['szacht1'] - 0.20, z=1.12, opis='gniazdko na szachcie, 20 od krawędzi, 112 nad posadzką', pewnosc='ok'),
    dict(id='K6', pokoj='salon', typ='wentylacja', sciana='y', lico=Y['szacht1'], kier=+1, poz=X['szacht1'] - 0.30, z=H - 0.20, opis='wentylacja szachtu 15 pod sufitem', pewnosc='poz≈'),
    dict(id='K7a', pokoj='salon', typ='woda_c', sciana='x', lico=X['wsch'], kier=-1, poz=1.30, z=0.55, opis='zlew – ciepła woda (64–94 od pilastra)', pewnosc='z≈'),
    dict(id='K7b', pokoj='salon', typ='woda_z', sciana='x', lico=X['wsch'], kier=-1, poz=1.16, z=0.55, opis='zlew – zimna woda', pewnosc='z≈'),
    dict(id='K8', pokoj='salon', typ='odplyw', sciana='x', lico=X['wsch'], kier=-1, poz=1.23, z=0.42, opis='odpływ zlewu', pewnosc='z≈'),
    dict(id='K9', pokoj='salon', typ='gniazdko', sciana='x', lico=X['wsch'], kier=-1, poz=1.78, z=0.50, opis='gniazdko (zmywarka/lodówka), 30 od pilastra', pewnosc='z≈'),
    dict(id='S1', pokoj='salon', typ='puszka_tv', sciana='x', lico=X['sal0'], kier=+1, poz=Y['pln'] - 1.26, z=0.30, szer=0.30, wys=0.15, opis='puszka RTV 126 od ściany z balkonem', pewnosc='z≈'),
    dict(id='S2', pokoj='salon', typ='gniazdko', sciana='x', lico=X['sal0'], kier=+1, poz=Y['pln'] - 0.45, z=0.30, opis='gniazdko przy balkonie', pewnosc='poz≈'),
    dict(id='P1', pokoj='przedpokoj', typ='skrzynka', sciana='x', lico=X['hol0'], kier=+1, poz=0.25, z=1.68, szer=0.30, wys=0.36, opis='rozdzielnica elektryczna', pewnosc='z≈'),
    dict(id='P2', pokoj='przedpokoj', typ='skrzynka', sciana='x', lico=X['hol0'], kier=+1, poz=0.25, z=0.62, szer=0.30, wys=0.40, opis='skrzynka teletechniczna', pewnosc='z≈'),
    dict(id='P3', pokoj='przedpokoj', typ='domofon', sciana='x', lico=X['hol0'], kier=+1, poz=0.88, z=1.55, opis='domofon', pewnosc='z≈'),
    dict(id='P4', pokoj='przedpokoj', typ='wlacznik', sciana='x', lico=X['hol0'], kier=+1, poz=0.62, z=1.10, opis='łączniki światła przy wejściu', pewnosc='z≈'),
    dict(id='P5', pokoj='przedpokoj', typ='wlacznik', sciana='y', lico=Y['hol1'], kier=-1, poz=-0.18, z=1.10, opis='łącznik podwójny (salon/aneks)', pewnosc='poz≈'),
    dict(id='B1', pokoj='sypialnia', typ='gniazdko', sciana='x', lico=X['zach'], kier=+1, poz=Y['syp0'] + 1.46, z=0.30, opis='gniazdko 146 od ściany pd.', pewnosc='ok'),
    dict(id='B2', pokoj='sypialnia', typ='wlacznik', sciana='x', lico=X['syp1'], kier=-1, poz=4.61, z=1.10, opis='łącznik przy drzwiach', pewnosc='poz≈'),
    dict(id='L1', pokoj='lazienka', typ='wentylacja', sciana='y', lico=Y['szacht1'], kier=+1, poz=X['zach'] + 0.25, z=H - 0.25, opis='wentylacja Ø20 w szachcie, 25 pod sufitem', pewnosc='ok'),
    dict(id='L2a', pokoj='lazienka', typ='woda_c', sciana='x', lico=X['zach'], kier=+1, poz=Y['szacht1'] + 0.40, z=0.55, opis='umywalka – ciepła woda (45 od szachtu)', pewnosc='ok'),
    dict(id='L2b', pokoj='lazienka', typ='woda_z', sciana='x', lico=X['zach'], kier=+1, poz=Y['szacht1'] + 0.50, z=0.55, opis='umywalka – zimna woda', pewnosc='ok'),
    dict(id='L3', pokoj='lazienka', typ='odplyw', sciana='x', lico=X['zach'], kier=+1, poz=Y['szacht1'] + 0.45, z=0.42, opis='odpływ umywalki', pewnosc='z≈'),
    dict(id='L4a', pokoj='lazienka', typ='woda_c', sciana='x', lico=X['zach'], kier=+1, poz=Y['laz1'] - 0.47, z=0.84, opis='wanna – ciepła woda (40 od ściany pn.)', pewnosc='ok'),
    dict(id='L4b', pokoj='lazienka', typ='woda_z', sciana='x', lico=X['zach'], kier=+1, poz=Y['laz1'] - 0.33, z=0.84, opis='wanna – zimna woda', pewnosc='ok'),
    dict(id='L5', pokoj='lazienka', typ='odplyw_wc', sciana='x', lico=X['szacht_laz1'], kier=+1, poz=0.15, z=0.15, opis='kanalizacja WC w szachcie, 15/15 od narożnika', pewnosc='ok'),
    dict(id='L6', pokoj='lazienka', typ='woda_z', sciana='y', lico=0.0, kier=+1, poz=X['szacht_laz1'] + 0.39, z=0.60, opis='woda WC, 39 od szachtu', pewnosc='ok'),
    dict(id='L7', pokoj='lazienka', typ='woda_z', sciana='y', lico=0.0, kier=+1, poz=X['laz1'] - 0.42, z=0.60, opis='woda pralki, 42 od narożnika', pewnosc='ok'),
    dict(id='L8', pokoj='lazienka', typ='odplyw', sciana='y', lico=0.0, kier=+1, poz=X['laz1'] - 0.42, z=0.40, opis='odpływ pralki', pewnosc='z≈'),
    dict(id='L9', pokoj='lazienka', typ='gniazdko', sciana='y', lico=0.0, kier=+1, poz=X['laz1'] - 0.14, z=1.07, opis='gniazdko (pralka), 14 od narożnika', pewnosc='z≈'),
    dict(id='L10', pokoj='lazienka', typ='gniazdko', sciana='x', lico=X['zach'], kier=+1, poz=Y['szacht1'] + 0.95, z=1.43, opis='gniazdko przy lustrze, 143 nad posadzką', pewnosc='poz≈'),
    dict(id='L11', pokoj='lazienka', typ='odplyw_podloga', x=X['laz1'] - 0.30, y=Y['laz1'] - 0.30, opis='odpływ w posadzce przy narożniku (wanna)', pewnosc='poz≈'),
]

SUFIT = {
    'salon': (1.45, 5.25), 'aneks': (1.95, 1.35), 'przedpokoj': (-0.55, 1.45),
    'sypialnia': (-1.53, 4.95), 'lazienka': (-2.05, 1.55),
}


def pole(pokoj):
    return sum(s * (x1 - x0) * (y1 - y0) for s, x0, x1, y0, y1 in POKOJE[pokoj]['prostokaty'])


def w_pokoju(pokoj, x, y):
    w = 0
    for s, x0, x1, y0, y1 in POKOJE[pokoj]['prostokaty']:
        if x0 - 1e-6 <= x <= x1 + 1e-6 and y0 - 1e-6 <= y <= y1 + 1e-6:
            w += s
    return w > 0


def punkt_xyz(p):
    if p['typ'] == 'odplyw_podloga':
        return p['x'], p['y'], 0.0
    if p['sciana'] == 'x':
        return p['lico'], p['poz'], p['z']
    return p['poz'], p['lico'], p['z']
