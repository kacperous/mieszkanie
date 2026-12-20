import json
from bl import call


def _ok(r, co):
    if r.get('status') != 'success':
        raise RuntimeError(f'{co}: {json.dumps(r)[:500]}')
    return r['result']


def nazwy_obiektow(mebel):
    if len(mebel.czesci) == 1:
        return {next(iter(mebel.czesci)): mebel.nazwa}
    return {mat: f'{mebel.nazwa}__{mat}' for mat in mebel.czesci}


def lista_obiektow():
    out, off = [], 0
    while True:
        r = _ok(call('list_scene_objects', limit=200, offset=off), 'lista')
        out += r['objects']
        if not r.get('truncated'):
            return out
        off = r['next_offset']


def istniejace():
    return {o['name'] for o in lista_obiektow()}


def wyslij(meble, kolekcja):
    call('manage_scene_collections', action='CREATE', collection_name=kolekcja)
    jest = istniejace()
    stare = [n for m in meble for n in nazwy_obiektow(m).values() if n in jest]
    if stare:
        _ok(call('remove_scene_objects', object_names=stare, confirm_remove=True), 'usun')
    for m in meble:
        for mat, nazwa in nazwy_obiektow(m).items():
            if not m.czesci[mat].v:
                continue
            _ok(call('create_geometry_object', name=nazwa, geometry=m.czesci[mat].geometry(), collection_name=kolekcja), nazwa)
            _ok(call('assign_material', material_name=mat, object_names=[nazwa]), nazwa)



def warianty(meble, kolekcja='Warianty_ukryte'):
    wyslij(meble, kolekcja)
    _ok(call('manage_scene_collections', action='SET_VISIBILITY', collection_name=kolekcja, hide_render=True, hide_viewport=True), kolekcja)
