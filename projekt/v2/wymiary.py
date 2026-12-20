H = 2.566
H_DRZWI = 2.05
H_WEJSCIE = 2.10
H_BALKON = 2.20
T_ZEW = 0.25

X = dict(
    syp0=0.0, syp1=3.09,
    biu0=3.19, biu1=5.16,
    sal0=5.26, wsch=7.84,
    laz0=0.20, laz1=1.94,
    hol0=2.04, szacht_hol1=2.59,
    szacht_kuch0=7.04,
    stopien=3.75, wneka0=4.21, filar0=4.47,
)
Y = dict(
    pld=0.0, pln=7.04,
    laz1=3.10, hol1=3.10, syp0=3.22, biu0=3.22,
    szacht1=0.65, hol2=2.42, wneka0=2.55, filar0=6.89,
)

BRYLY = [
    ('Sciana_zach_sypialnia', (-T_ZEW, X['syp0'], Y['laz1'], Y['pln'])),
    ('Sciana_zach_lazienka', (-T_ZEW, X['laz0'], 0.0, Y['laz1'])),
    ('Sciana_wsch', (X['wsch'], X['wsch'] + T_ZEW, 0.0, Y['pln'])),
    ('Szacht_przedpokoj', (X['hol0'], X['szacht_hol1'], Y['pld'], Y['szacht1'])),
    ('Szacht_kuchnia', (X['szacht_kuch0'], X['wsch'], Y['pld'], Y['szacht1'])),
    ('Szacht_przy_biurze', (X['stopien'], X['wneka0'], Y['hol2'], Y['biu0'])),
    ('Sciana_wneki_pld', (X['wneka0'], X['sal0'], Y['hol2'], Y['wneka0'])),
    ('Sciana_sypialnia_biuro', (X['syp1'], X['biu0'], Y['syp0'], Y['pln'])),
    ('Filar_biuro', (X['filar0'], X['biu1'], Y['filar0'], Y['pln'])),
]

SCIANY_Z_OTWORAMI = [
    dict(nazwa='Sciana_pld', os='x', a0=-T_ZEW, a1=X['wsch'] + T_ZEW, t0=-T_ZEW, t1=0.0,
         otwory=[('Drzwi_wejsciowe', 4.06, 5.12, 0.0, H_WEJSCIE)]),
    dict(nazwa='Sciana_pln', os='x', a0=-T_ZEW, a1=X['wsch'] + T_ZEW, t0=Y['pln'], t1=Y['pln'] + T_ZEW,
         otwory=[('Drzwi_balkon_sypialnia', 1.64, 2.58, 0.0, H_BALKON),
                 ('Okno_biuro', 3.26, 4.12, 0.23, H_BALKON),
                 ('Drzwi_balkon_salon', 6.00, 7.56, 0.0, H_BALKON)]),
    dict(nazwa='Sciana_lazienka_przedpokoj', os='y', a0=0.0, a1=Y['laz1'], t0=X['laz1'], t1=X['hol0'],
         otwory=[('Drzwi_lazienka', 1.15, 2.06, 0.0, H_DRZWI)]),
    dict(nazwa='Sciana_pln_przedpokoju', os='x', a0=0.0, a1=X['stopien'], t0=Y['hol1'], t1=Y['syp0'],
         otwory=[('Drzwi_sypialnia', 2.11, 3.02, 0.0, H_DRZWI)]),
    dict(nazwa='Sciana_biuro_salon', os='y', a0=Y['wneka0'], a1=Y['pln'], t0=X['biu1'], t1=X['sal0'],
         otwory=[('Drzwi_biuro', 3.46, 4.37, 0.0, H_DRZWI)]),
]

DRZWI = {
    'Drzwi_wejsciowe': dict(os='x', sciana=0.0, od=4.06, do=5.12, zawias=5.12, do_wnetrza=+1, skrzydlo=0.90),
    'Drzwi_lazienka': dict(os='y', sciana=X['laz1'], od=1.15, do=2.06, zawias=2.06, do_wnetrza=-1, skrzydlo=0.80),
    'Drzwi_sypialnia': dict(os='x', sciana=Y['syp0'], od=2.11, do=3.02, zawias=2.11, do_wnetrza=+1, skrzydlo=0.80),
    'Drzwi_biuro': dict(os='y', sciana=X['biu1'], od=3.46, do=4.37, zawias=3.46, do_wnetrza=-1, skrzydlo=0.80),
    'Drzwi_balkon_salon': dict(os='x', sciana=Y['pln'], od=6.78, do=7.56, zawias=7.56, do_wnetrza=-1, skrzydlo=0.78),
    'Drzwi_balkon_sypialnia': dict(os='x', sciana=Y['pln'], od=1.64, do=2.58, zawias=2.58, do_wnetrza=-1, skrzydlo=0.86),
}

POKOJE = {
    'lazienka': dict(etykieta='Łazienka', prostokaty=[(+1, X['laz0'], X['laz1'], 0.0, Y['laz1'])]),
    'sypialnia': dict(etykieta='Sypialnia', prostokaty=[(+1, X['syp0'], X['syp1'], Y['syp0'], Y['pln'])]),
    'biuro': dict(etykieta='Biuro', prostokaty=[(+1, X['biu0'], X['biu1'], Y['biu0'], Y['pln']),
                                               (+1, X['wneka0'], X['biu1'], Y['wneka0'], Y['biu0']),
                                               (-1, X['filar0'], X['biu1'], Y['filar0'], Y['pln'])]),
    'przedpokoj': dict(etykieta='Przedpokój', prostokaty=[(+1, X['hol0'], X['sal0'], 0.0, Y['hol1']),
                                                          (-1, X['hol0'], X['szacht_hol1'], 0.0, Y['szacht1']),
                                                          (-1, X['stopien'], X['sal0'], Y['hol2'], Y['hol1'])]),
    'salon': dict(etykieta='Salon z aneksem', prostokaty=[(+1, X['sal0'], X['wsch'], 0.0, Y['pln']),
                                                         (-1, X['szacht_kuch0'], X['wsch'], 0.0, Y['szacht1'])]),
}

GRZEJNIKI = {
    'Grzejnik_salon': dict(sciana='x', lico=X['wsch'], kier=-1, od=5.44, do=6.44, z0=0.16, z1=0.76, typ='plytowy'),
    'Grzejnik_sypialnia': dict(sciana='y', lico=Y['pln'], kier=-1, od=0.70, do=1.41, z0=0.15, z1=0.75, typ='plytowy'),
    'Grzejnik_biuro': dict(sciana='x', lico=X['biu0'], kier=+1, od=6.24, do=6.74, z0=0.15, z1=0.75, typ='plytowy'),
    'Grzejnik_lazienka': dict(sciana='y', lico=0.0, kier=+1, od=0.40, do=0.90, z0=1.16, z1=2.36, typ='drabinka'),
}

PUNKTY = [
    dict(id='L1', pokoj='lazienka', typ='gniazdko', sciana='x', lico=X['laz0'], kier=+1, poz=0.15, z=1.10, opis='gniazdko 15 cm od ściany pd.', pewnosc='z≈'),
    dict(id='L2', pokoj='lazienka', typ='gniazdko', sciana='x', lico=X['laz0'], kier=+1, poz=1.50, z=1.40, opis='gniazdko przy lustrze, 150 od ściany pd.', pewnosc='z≈'),
    dict(id='L3', pokoj='lazienka', typ='swiatlo', sciana='x', lico=X['laz0'], kier=+1, poz=1.80, z=1.95, opis='wypust światła nad lustro', pewnosc='z≈'),
    dict(id='L4a', pokoj='lazienka', typ='woda_c', sciana='x', lico=X['laz0'], kier=+1, poz=1.725, z=0.55, opis='umywalka – ciepła woda (oś 180)', pewnosc='ok'),
    dict(id='L4b', pokoj='lazienka', typ='woda_z', sciana='x', lico=X['laz0'], kier=+1, poz=1.875, z=0.55, opis='umywalka – zimna woda (oś 180)', pewnosc='ok'),
    dict(id='L5', pokoj='lazienka', typ='odplyw', sciana='x', lico=X['laz0'], kier=+1, poz=1.80, z=0.45, opis='odpływ umywalki', pewnosc='z≈'),
    dict(id='L6a', pokoj='lazienka', typ='woda_c', sciana='x', lico=X['laz0'], kier=+1, poz=2.625, z=0.80, opis='prysznic – ciepła woda (40 od ściany pn.)', pewnosc='ok'),
    dict(id='L6b', pokoj='lazienka', typ='woda_z', sciana='x', lico=X['laz0'], kier=+1, poz=2.775, z=0.80, opis='prysznic – zimna woda (40 od ściany pn.)', pewnosc='ok'),
    dict(id='L7', pokoj='lazienka', typ='odplyw_podloga', x=X['laz0'] + 0.50, y=Y['laz1'] - 0.50, opis='odpływ prysznica w posadzce 50/50 od narożnika', pewnosc='ok'),
    dict(id='L8a', pokoj='lazienka', typ='woda_z', sciana='y', lico=0.0, kier=+1, poz=X['laz1'] - 0.67, z=0.60, opis='podejście wody 67 od ściany drzwiowej', pewnosc='ok'),
    dict(id='L8b', pokoj='lazienka', typ='woda_z', sciana='y', lico=0.0, kier=+1, poz=X['laz1'] - 1.14, z=0.60, opis='podejście wody 67+47 od ściany drzwiowej', pewnosc='ok'),
    dict(id='L9', pokoj='lazienka', typ='odplyw', sciana='y', lico=0.0, kier=+1, poz=X['laz0'] + 0.55, z=0.15, opis='odpływ (pralka) 55 od ściany zach., 15 nad posadzką', pewnosc='ok'),
    dict(id='L10', pokoj='lazienka', typ='odplyw_wc', sciana='x', lico=X['laz1'], kier=-1, poz=0.20, z=0.12, opis='odpływ kanalizacji WC przy narożniku pd.-wsch.', pewnosc='poz≈'),
    dict(id='L11', pokoj='lazienka', typ='wentylacja', sciana='x', lico=X['laz1'], kier=-1, poz=0.40, z=2.30, opis='kratka wentylacyjna 20 od sufitu, 40 od narożnika', pewnosc='ok'),
    dict(id='S1', pokoj='sypialnia', typ='gniazdko', sciana='x', lico=X['syp0'], kier=+1, poz=Y['syp0'] + 1.20, z=0.35, opis='gniazdko 120 od ściany pd., 35 nad posadzką', pewnosc='ok'),
    dict(id='S2', pokoj='sypialnia', typ='wlacznik', sciana='x', lico=X['syp1'], kier=-1, poz=Y['syp0'] + 0.15, z=1.10, opis='włącznik światła przy drzwiach', pewnosc='z≈'),
    dict(id='S3', pokoj='sypialnia', typ='gniazdko', sciana='x', lico=X['syp1'], kier=-1, poz=Y['syp0'] + 0.15, z=0.30, opis='gniazdko 15 od narożnika', pewnosc='z≈'),
    dict(id='B1', pokoj='biuro', typ='wlacznik', sciana='x', lico=X['biu1'], kier=-1, poz=4.37 + 0.15, z=1.10, opis='włącznik 15 od ościeżnicy', pewnosc='z≈'),
    dict(id='B2', pokoj='biuro', typ='gniazdko', sciana='x', lico=X['biu1'], kier=-1, poz=4.37 + 0.15, z=0.30, opis='gniazdko 15 od ościeżnicy', pewnosc='z≈'),
    dict(id='B3', pokoj='biuro', typ='gniazdko', sciana='x', lico=X['biu0'], kier=+1, poz=Y['biu0'] + 1.83, z=0.55, opis='gniazdko 183 od ściany pd.', pewnosc='z≈'),
    dict(id='B4', pokoj='biuro', typ='gniazdko', sciana='x', lico=X['biu0'], kier=+1, poz=6.80, z=2.20, opis='gniazdko wysoko przy oknie', pewnosc='poz≈'),
    dict(id='P1', pokoj='przedpokoj', typ='domofon', sciana='y', lico=Y['hol2'], kier=-1, poz=X['stopien'] + 0.63, z=1.60, opis='domofon 63 od narożnika, dół 150', pewnosc='ok'),
    dict(id='P2', pokoj='przedpokoj', typ='wlacznik', sciana='y', lico=0.0, kier=+1, poz=3.92, z=1.05, opis='włącznik przy drzwiach wejściowych', pewnosc='poz≈'),
    dict(id='P3', pokoj='przedpokoj', typ='skrzynka', sciana='y', lico=0.0, kier=+1, poz=3.57, z=1.45, szer=0.38, wys=0.32, opis='skrzynka smart home / rozdzielnica (76 od szachtu)', pewnosc='z≈'),
    dict(id='P4', pokoj='przedpokoj', typ='skrzynka', sciana='y', lico=0.0, kier=+1, poz=3.54, z=0.55, szer=0.34, wys=0.42, opis='skrzynka teletechniczna', pewnosc='poz≈'),
    dict(id='K1a', pokoj='salon', typ='woda_c', sciana='y', lico=0.0, kier=+1, poz=X['szacht_kuch0'] - 0.28 + 0.075, z=0.60, opis='zlew – woda (28 od szachtu)', pewnosc='z≈'),
    dict(id='K1b', pokoj='salon', typ='woda_z', sciana='y', lico=0.0, kier=+1, poz=X['szacht_kuch0'] - 0.28 - 0.075, z=0.60, opis='zlew – woda (28 od szachtu)', pewnosc='z≈'),
    dict(id='K2', pokoj='salon', typ='odplyw', sciana='y', lico=0.0, kier=+1, poz=X['szacht_kuch0'] - 0.28, z=0.48, opis='odpływ zlewu', pewnosc='z≈'),
    dict(id='K3', pokoj='salon', typ='gniazdko', sciana='y', lico=0.0, kier=+1, poz=X['szacht_kuch0'] - 0.54, z=0.40, opis='gniazdko 54 od szachtu (zmywarka)', pewnosc='z≈'),
    dict(id='K4', pokoj='salon', typ='gniazdko', sciana='y', lico=0.0, kier=+1, poz=5.12 + 0.45, z=1.10, opis='gniazdko 45 od ościeżnicy drzwi wejściowych', pewnosc='z≈'),
    dict(id='K5', pokoj='salon', typ='gniazdko', sciana='x', lico=X['wsch'], kier=-1, poz=Y['szacht1'] + 1.50, z=1.13, opis='gniazdko nad blatem, 150 od szachtu, 113 nad posadzką', pewnosc='ok'),
    dict(id='K6', pokoj='salon', typ='gniazdko', sciana='x', lico=X['wsch'], kier=-1, poz=Y['szacht1'] + 0.64, z=H - 0.45, opis='gniazdko okapu, 64 od szachtu, 45 pod sufitem', pewnosc='ok'),
    dict(id='K7', pokoj='salon', typ='wentylacja', sciana='x', lico=X['szacht_kuch0'], kier=-1, poz=0.30, z=H - 0.22, opis='wentylacja w szachcie, 15 od sufitu, 25 od ściany pd.', pewnosc='ok'),
    dict(id='K8', pokoj='salon', typ='gniazdko', sciana='y', lico=Y['pln'], kier=-1, poz=7.70, z=2.15, opis='gniazdko pod klimatyzację', pewnosc='poz≈'),
    dict(id='K9', pokoj='salon', typ='puszka_tv', sciana='x', lico=X['sal0'], kier=+1, poz=4.37 + 1.15, z=0.35, szer=0.30, wys=0.15, opis='puszka na kable TV, 115 od ościeżnicy biura', pewnosc='z≈'),
    dict(id='K10', pokoj='salon', typ='wlacznik', sciana='x', lico=X['sal0'], kier=+1, poz=2.85, z=1.10, opis='włącznik światła salonu', pewnosc='poz≈'),
]

SUFIT = {
    'sypialnia': (1.54, 5.14), 'biuro': (4.17, 5.60), 'salon': (6.55, 5.90), 'jadalnia': (6.55, 3.60),
    'kuchnia': (6.20, 1.60), 'przedpokoj': (3.20, 1.50), 'lazienka': (1.03, 1.55),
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
