import json
import os
from bl import call
from siatka import Mebel
from wyslij import _ok

PLIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dekor_oryginaly.json')
DEKOR = {
    'potted_plant_01': dict(cel=(5.78, 6.15, 0.008), skala=1.0, pokoj='salon', bbox=(-0.338, 0.249, -0.270, 0.364), podloga=True),
    'potted_plant_02': dict(cel=(0.35, 6.775, 0.008), skala=0.7, pokoj='sypialnia', bbox=(-0.397, 0.304, -0.223, 0.420), podloga=True),
    'potted_plant_04': dict(cel=(3.62, 6.78, 0.75), skala=1.0, pokoj='biuro', bbox=(-0.062, 0.084, -0.101, 0.072), podloga=False),
    'ceramic_vase_03': dict(cel=(7.55, 2.85, 0.92), skala=1.0, pokoj='salon', bbox=(-0.056, 0.056, -0.056, 0.056), podloga=False),
}


def obiekty():
    out = []
    for asset, d in DEKOR.items():
        x, y, z = d['cel']; s = d['skala']; bx0, bx1, by0, by1 = d['bbox']
        m = Mebel(f'Dekor_{asset}', d['pokoj'], kolizja=d['podloga'])
        m.czesc('obrys').box(x + s * bx0, x + s * bx1, y + s * by0, y + s * by1, z, z + 0.5)
        out.append(m)
    return out


def _czesci(asset):
    from wyslij import lista_obiektow
    return [o['name'] for o in lista_obiektow() if o['name'] == asset or o['name'].startswith(asset + '_')]


def rozmiesc():
    oryg = json.load(open(PLIK)) if os.path.exists(PLIK) else {}
    for asset, d in DEKOR.items():
        for n in _czesci(asset):
            if n not in oryg:
                info = _ok(call('get_object_info', name=n), n)
                oryg[n] = info['location']
            s = d['skala']
            loc = [d['cel'][i] + s * oryg[n][i] for i in range(3)]
            _ok(call('set_object_transform', object_name=n, patch=dict(location=loc, scale=[s, s, s])), n)
            call('manage_scene_collections', action='CREATE', collection_name='Dekoracje')
            call('manage_scene_collections', action='LINK_OBJECTS', collection_name='Dekoracje', object_names=[n])
            call('manage_scene_collections', action='UNLINK_OBJECTS', collection_name='Scene Collection', object_names=[n])
    json.dump(oryg, open(PLIK, 'w'), indent=1)
