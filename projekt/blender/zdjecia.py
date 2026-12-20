import os
import sys
from bl import call
from wyslij import _ok
import swiatlo
import rend

KATALOG = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'rendery', 'zdjecia'))

NOWE_KAMERY = {
    'Kam_z_wejscie': dict(location=[4.55, 0.45, 1.6], look_at_point=[4.45, 2.43, 1.35], optics=dict(lens=16)),
    'Kam_z_hol_lazienka': dict(location=[4.35, 1.55, 1.6], look_at_point=[2.3, 1.0, 1.25], optics=dict(lens=16)),
    'Kam_z_kuchnia_blat': dict(location=[5.55, 2.05, 1.6], look_at_point=[7.7, 0.5, 1.1], optics=dict(lens=16)),
    'Kam_z_biuro_szafa': dict(location=[4.6, 6.6, 1.5], look_at_point=[3.9, 3.3, 1.1], optics=dict(lens=16)),
    'Kam_z_sypialnia_okno': dict(location=[2.65, 3.6, 1.6], look_at_point=[0.2, 5.6, 0.95], optics=dict(lens=16)),
    'Kam_z_salon_balkon': dict(location=[5.6, 3.7, 1.55], look_at_point=[6.9, 7.0, 1.0], optics=dict(lens=16)),
    'Kam_z_lazienka_umywalka': dict(location=[1.75, 1.35, 1.6], look_at_point=[0.3, 0.95, 0.6], optics=dict(lens=14)),
    'Kam_z_lazienka_prysznic': dict(location=[1.7, 1.75, 1.6], look_at_point=[0.45, 2.75, 1.15], optics=dict(lens=14)),
}

D, DW, W = ['dzien'], ['dzien', 'wieczor'], ['wieczor']

UJECIA = [
    dict(pokoj='przedpokoj', nr=1, opis='wejscie', kamera='Kam_z_wejscie', pory=DW),
    dict(pokoj='przedpokoj', nr=2, opis='szafa', kamera='Kam_przedpokoj', pory=D),
    dict(pokoj='przedpokoj', nr=3, opis='pralnia', kamera='Kam_z_hol_lazienka', pory=D),
    dict(pokoj='kuchnia', nr=1, opis='bar', kamera='Kam_jadalnia_ref', pory=DW),
    dict(pokoj='kuchnia', nr=2, opis='z_holu', kamera='Kam_kuchnia', pory=D),
    dict(pokoj='kuchnia', nr=3, opis='blat', kamera='Kam_z_kuchnia_blat', pory=D),
    dict(pokoj='salon', nr=1, opis='kanapa', kamera='Kam_salon_kanapa', pory=DW),
    dict(pokoj='salon', nr=2, opis='tv', kamera='Kam_salon_tv', pory=DW),
    dict(pokoj='salon', nr=3, opis='balkon', kamera='Kam_z_salon_balkon', pory=D),
    dict(pokoj='biuro', nr=1, opis='mapa', kamera='Kam_biuro_mapa', pory=DW),
    dict(pokoj='biuro', nr=2, opis='okno', kamera='Kam_biuro', pory=D),
    dict(pokoj='biuro', nr=3, opis='szafa_regal', kamera='Kam_z_biuro_szafa', pory=D),
    dict(pokoj='sypialnia', nr=1, opis='lozko', kamera='Kam_sypialnia_lozko', pory=DW),
    dict(pokoj='sypialnia', nr=2, opis='okno', kamera='Kam_sypialnia', pory=D),
    dict(pokoj='sypialnia', nr=3, opis='szafa', kamera='Kam_z_sypialnia_okno', pory=D),
    dict(pokoj='lazienka', nr=1, opis='calosc', kamera='Kam_lazienka', pory=W, ekspozycja=-0.6),
    dict(pokoj='lazienka', nr=2, opis='umywalka', kamera='Kam_z_lazienka_umywalka', pory=W, ekspozycja=-0.6),
    dict(pokoj='lazienka', nr=3, opis='prysznic', kamera='Kam_z_lazienka_prysznic', pory=W, ekspozycja=-0.6),
    dict(pokoj='rzut', nr=1, opis='z_gory', kamera='Kam_gora', pory=D, bez_stropu=True, rx=1600, ry=1600),
    dict(pokoj='rzut', nr=2, opis='izometria', kamera='Kam_iso_balkony', pory=D, bez_stropu=True, rx=1600, ry=1000),
]


def sciezka(u, pora, katalog=KATALOG):
    return os.path.join(katalog, u['pokoj'], f"{u['nr']:02d}_{u['opis']}_{pora}.png")


def utworz_kamery():
    for n, p in NOWE_KAMERY.items():
        call('remove_scene_objects', object_names=[n], confirm_remove=True)
        _ok(call('create_camera', scene_name='Scene', collection_name='Kamery_Swiatlo', name=n, **dict(p, optics=dict(p['optics'], clip_start=0.05))), n)


def renderuj(katalog=KATALOG, rx=1200, ry=1600, probki=128):
    call('configure_color_management', scene_name='Scene', exposure=0.6)
    for pora in ('dzien', 'wieczor'):
        zadania = [u for u in UJECIA if pora in u['pory'] and not os.path.exists(sciezka(u, pora, katalog))]
        if not zadania:
            continue
        swiatlo.ustaw_pore(pora)
        for u in zadania:
            plik = sciezka(u, pora, katalog)
            os.makedirs(os.path.dirname(plik), exist_ok=True)
            call('configure_color_management', scene_name='Scene', exposure=u.get('ekspozycja', 0.6))
            t = rend.renderuj(u['kamera'], u.get('bez_stropu', False), u.get('rx', rx), u.get('ry', ry), plik, probki)
            print(os.path.relpath(plik, katalog), t, flush=True)
    call('configure_color_management', scene_name='Scene', exposure=0.6)
    swiatlo.ustaw_pore('dzien')
    call('manage_scene_collections', action='SET_VISIBILITY', collection_name='Strop', hide_render=False)


if __name__ == '__main__':
    if sys.argv[1] == 'kamery':
        utworz_kamery()
    else:
        a = [int(x) for x in sys.argv[3:6]]
        renderuj(os.path.abspath(sys.argv[2]), *a)
