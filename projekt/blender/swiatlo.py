import json
from bl import call
from siatka import Mebel
from geom import SUFIT, H
from wyslij import _ok, wyslij

T = dict(use_temperature=True, temperature=2700)


def _zrodlo(name, typ, loc, energy, rot=(0.0, 0.0, 0.0), **kw):
    return dict(name=name, light_type=typ, location=list(loc), rotation_euler=list(rot), settings=dict(T, energy=energy, **kw))


def _przewod(c, x, y, z0):
    c.box(x - 0.003, x + 0.003, y - 0.003, y + 0.003, z0, H - 0.005)
    c.cyl(x, y, 0.05, H - 0.03, H, n=24)


def _lampion(nazwa, pokoj, x, y, r, zc, sz=1.0):
    m = Mebel(nazwa, pokoj, kolizja=False)
    m.czesc('Papier_lampa').kula(x, y, zc, r, n=36, m=20, sz=sz)
    _przewod(m.czesc('Czarny_mat'), x, y, zc + r * sz - 0.01)
    return m


def _beben(nazwa, pokoj, x, y, r, z0, z1):
    m = Mebel(nazwa, pokoj, kolizja=False)
    m.czesc('Papier_lampa').cyl(x, y, r, z0, z1, n=40)
    _przewod(m.czesc('Czarny_mat'), x, y, z1)
    return m


def _szyna(nazwa, pokoj, x, y, dl, n_spotow, os_='x'):
    m = Mebel(nazwa, pokoj, kolizja=False)
    r = m.czesc('Mosiadz'); c = m.czesc('Czarny_mat')
    if os_ == 'x':
        c.box(x - dl / 2, x + dl / 2, y - 0.02, y + 0.02, H - 0.035, H)
    else:
        c.box(x - 0.02, x + 0.02, y - dl / 2, y + dl / 2, H - 0.035, H)
    for i in range(n_spotow):
        t = -dl / 2 + dl * (i + 0.5) / n_spotow
        px, py = (x + t, y) if os_ == 'x' else (x, y + t)
        r.cyl(px, py, 0.035, H - 0.19, H - 0.06, n=20)
        r.box(px - 0.005, px + 0.005, py - 0.005, py + 0.005, H - 0.06, H - 0.035)
    return m


def _plafon(nazwa, pokoj, x, y):
    m = Mebel(nazwa, pokoj, kolizja=False)
    m.czesc('Mosiadz').cyl(x, y, 0.16, H - 0.02, H, n=40)
    m.czesc('Papier_lampa').cyl(x, y, 0.15, H - 0.07, H - 0.02, n=40)
    return m


def obiekty():
    s, b, sa, k, p, l = (SUFIT[n] for n in ('sypialnia', 'biuro', 'salon', 'kuchnia', 'przedpokoj', 'lazienka'))
    return [
        _lampion('Sypialnia_Lampa_sufit', 'sypialnia', *s, 0.24, 2.10),
        _beben('Biuro_Lampa_sufit', 'biuro', *b, 0.22, 1.95, 2.22),
        _lampion('Salon_Lampa_sufit', 'salon', *sa, 0.30, 2.25, sz=0.75),
        _szyna('Kuchnia_Lampa_sufit', 'salon', *k, 1.0, 3, os_='y'),
        _szyna('Przedpokoj_Lampa_sufit', 'przedpokoj', *p, 1.6, 4, os_='x'),
        _plafon('Lazienka_Lampa_sufit', 'lazienka', *l),
    ]


def _spoty(prefix, x, y, dl, n, os_):
    out = []
    for i in range(n):
        t = -dl / 2 + dl * (i + 0.5) / n
        px, py = (x + t, y) if os_ == 'x' else (x, y + t)
        out.append(_zrodlo(f'{prefix}_{i + 1}', 'SPOT', (px, py, H - 0.20), 60, spot_size=1.2, spot_blend=0.6, shadow_soft_size=0.03))
    return out


ZRODLA = [
    _zrodlo('sypialnia_lampa', 'POINT', (SUFIT['sypialnia'][0], SUFIT['sypialnia'][1], 2.10), 60, shadow_soft_size=0.18),
    _zrodlo('sypialnia_kinkiet_1', 'POINT', (0.25, 4.27, 1.36), 12, shadow_soft_size=0.06),
    _zrodlo('sypialnia_kinkiet_2', 'POINT', (0.25, 6.41, 1.36), 12, shadow_soft_size=0.06),
    _zrodlo('biuro_lampa', 'POINT', (SUFIT['biuro'][0], SUFIT['biuro'][1], 2.08), 60, shadow_soft_size=0.15),
    _zrodlo('biuro_lampka_1', 'SPOT', (3.32, 6.28, 1.10), 15, spot_size=1.6, spot_blend=0.8, shadow_soft_size=0.04),
    _zrodlo('biuro_lampka_2', 'SPOT', (3.32, 4.12, 1.10), 15, spot_size=1.6, spot_blend=0.8, shadow_soft_size=0.04),
    _zrodlo('salon_lampa', 'POINT', (SUFIT['salon'][0], SUFIT['salon'][1], 2.25), 70, shadow_soft_size=0.2),
    _zrodlo('salon_lampa_podlogowa', 'POINT', (5.50, 6.80, 1.42), 30, shadow_soft_size=0.12),
    _zrodlo('jadalnia_lampa', 'POINT', (6.95, 2.97, 1.75), 70, shadow_soft_size=0.2),
    _zrodlo('kuchnia_led_a', 'AREA', (6.20, 0.27, 1.44), 12, size=0.56, size_y=0.03, shape='RECTANGLE'),
    _zrodlo('kuchnia_led_b', 'AREA', (7.566, 1.63, 1.44), 15, size=0.03, size_y=1.9, shape='RECTANGLE'),
    _zrodlo('lazienka_plafon', 'POINT', (SUFIT['lazienka'][0], SUFIT['lazienka'][1], 2.50), 30, shadow_soft_size=0.12, temperature=3500),
    _zrodlo('lazienka_lustro', 'AREA', (0.20, 1.60, 1.16), 10, size=0.5, size_y=0.03, shape='RECTANGLE', temperature=3500),
] + _spoty('kuchnia_spot', *SUFIT['kuchnia'], 1.0, 3, 'y') + _spoty('przedpokoj_spot', *SUFIT['przedpokoj'], 1.6, 4, 'x')


def wyslij_zrodla(kolekcja='Swiatlo_lampy'):
    from wyslij import istniejace
    call('manage_scene_collections', action='CREATE', collection_name=kolekcja)
    jest = istniejace()
    if 'Lampa_lazienka' in jest:
        call('remove_scene_objects', object_names=['Lampa_lazienka'], confirm_remove=True)
    for z in ZRODLA:
        obecne = [n for n in jest if n == z['name'] or n.startswith(z['name'] + '_v')]
        if obecne:
            n = obecne[0]
            _ok(call('configure_light', light_name=n, patch=z['settings']), n)
            _ok(call('set_object_transform', object_name=n, patch=dict(location=z['location'], rotation_euler=z['rotation_euler'])), n)
            continue
        for wersja in ('', '_v2', '_v3', '_v4', '_v5'):
            r = call('create_light', scene_name='Scene', collection_name=kolekcja, **dict(z, name=z['name'] + wersja))
            if r.get('status') == 'success':
                break
        else:
            raise RuntimeError(z['name'])


def ustaw_pore(pora):
    dzien = pora == 'dzien'
    _ok(call('manage_scene_collections', action='SET_VISIBILITY', collection_name='Slonce_kol', hide_render=not dzien), 'slonce')
    _ok(call('manage_scene_collections', action='SET_VISIBILITY', collection_name='Swiatlo_lampy', hide_render=dzien), 'lampy')
    _ok(call('configure_procedural_sky', scene_name='Scene', settings=dict(sun_disc=False, sun_elevation=0.6 if dzien else -0.05,
                                                                          background_strength=0.6 if dzien else 0.03)), 'niebo')
