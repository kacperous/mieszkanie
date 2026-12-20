import json
import os
from bl import call

TEKSTURY = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'tekstury', 'tekstury.json')))
_LWT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tekstury', 'long_white_tiles')

PLASKIE = {
    'Fronty_biale_shaker': dict(base_color=[0.90, 0.89, 0.86, 1], roughness=0.4),
    'Mosiadz': dict(base_color=[0.86, 0.66, 0.36, 1], metallic=1.0, roughness=0.28),
    'Blat_bialy': dict(base_color=[0.93, 0.92, 0.90, 1], roughness=0.2, coat_weight=0.3),
    'Korek': dict(base_color=[0.62, 0.44, 0.27, 1], roughness=0.95),
    'Listwa_biala': dict(base_color=[0.93, 0.93, 0.91, 1], roughness=0.35),
    'Czarny_mat': dict(base_color=[0.02, 0.02, 0.022, 1], roughness=0.45),
    'Ekran': dict(base_color=[0.005, 0.005, 0.006, 1], roughness=0.08),
    'Stal_nierdzewna': dict(base_color=[0.75, 0.75, 0.74, 1], metallic=1.0, roughness=0.32),
    'AGD_biale': dict(base_color=[0.92, 0.92, 0.91, 1], roughness=0.3, coat_weight=0.3),
    'Ceramika_biala': dict(base_color=[0.95, 0.95, 0.94, 1], roughness=0.1, coat_weight=0.6),
    'Szklo_prysznic': dict(base_color=[0.9, 0.95, 0.95, 1], roughness=0.02, alpha=0.18, surface_render_method='BLENDED'),
    'Papier_lampa': dict(base_color=[0.98, 0.95, 0.88, 1], roughness=0.9, emission_color=[1.0, 0.72, 0.42, 1], emission_strength=6.0),
    'Swiatlo_LED': dict(base_color=[1, 0.8, 0.55, 1], emission_color=[1.0, 0.72, 0.42, 1], emission_strength=25.0),
    'Zielen_liscie': dict(base_color=[0.08, 0.2, 0.07, 1], roughness=0.55),
    'Ceramika_terakota': dict(base_color=[0.62, 0.33, 0.2, 1], roughness=0.8),
    'Ceramika_kremowa': dict(base_color=[0.86, 0.8, 0.7, 1], roughness=0.6),
    'Tkanina_bezowa': dict(base_color=[0.78, 0.71, 0.6, 1], roughness=0.95),
    'Tkanina_zielona': dict(base_color=[0.24, 0.3, 0.2, 1], roughness=0.95),
    'Tkanina_rdzawa': dict(base_color=[0.55, 0.27, 0.14, 1], roughness=0.95),
    'Plakat_1': dict(base_color=[0.75, 0.45, 0.25, 1], roughness=0.7),
    'Plakat_2': dict(base_color=[0.35, 0.42, 0.38, 1], roughness=0.7),
    'Mapa_swiata': dict(base_color=[0.82, 0.76, 0.62, 1], roughness=0.8),
    'Mapa_lad': dict(base_color=[0.42, 0.52, 0.4, 1], roughness=0.8),
    'Zdjecie': dict(base_color=[0.95, 0.93, 0.9, 1], roughness=0.4),
    'Pinezka': dict(base_color=[0.75, 0.08, 0.05, 1], roughness=0.3),
    'Materac_bialy': dict(base_color=[0.92, 0.91, 0.88, 1], roughness=0.9),
    'Ksiazki': dict(base_color=[0.45, 0.32, 0.22, 1], roughness=0.8),
    'Trawertyn': dict(base_color=[0.80, 0.72, 0.61, 1], roughness=0.55),
    'Trawertyn_podloga': dict(base_color=[0.72, 0.64, 0.53, 1], roughness=0.6),
    'Plytka_zielona': dict(base_color=[0.27, 0.40, 0.30, 1], roughness=0.12, coat_weight=0.5),
    'Fuga_jasna': dict(base_color=[0.84, 0.82, 0.77, 1], roughness=0.8),
    'Welur_zielony': dict(base_color=[0.10, 0.20, 0.10, 1], roughness=0.7),
    'Fuga': dict(base_color=[0.62, 0.56, 0.48, 1], roughness=0.8),
}

TEKSTUROWANE = {
    'Panel_jodelka_dab': ('herringbone_parquet', 4.0, dict(roughness=0.45), None),
    'Cegla_biala': ('whitewashed_brick', 2.0, dict(roughness=0.9), None),
    'Plytka_cegielka_biala': (None, 1.27, dict(roughness=0.15),
                              {'base_color': os.path.join(_LWT, 'long_white_tiles_diff_rot_2k.jpg'),
                               'roughness': os.path.join(_LWT, 'long_white_tiles_rough_rot_2k.jpg')}),
    'Plytka_podloga_lazienka': ('marble_01', 1.5, dict(roughness=0.4), None),
    'Plytka_sciana_lazienka': ('marble_01', 1.5, dict(roughness=0.3), None),
    'Orzech': ('walnut_veneer', 1.8, dict(roughness=0.5), None),
    'Dab_jasny': ('white_oak_veneer', 0.5, dict(roughness=0.5), None),
    'Len_owsiany': ('rough_linen', 0.27, dict(base_color=[0.74, 0.66, 0.54, 1]), ('normal', 'roughness')),
    'Len_bialy': ('rough_linen', 0.27, dict(base_color=[0.9, 0.88, 0.83, 1]), ('normal', 'roughness')),
    'Juta': ('rough_linen', 0.12, dict(base_color=[0.58, 0.45, 0.28, 1]), ('normal', 'roughness')),
    'Boucle_kremowy': ('wool_boucle', 0.3, dict(base_color=[0.91, 0.87, 0.80, 1]), ('normal', 'roughness')),
    'Welna_kremowa': ('poly_wool_herringbone', 0.27, dict(base_color=[0.86, 0.81, 0.71, 1]), ('normal', 'roughness')),
    'Welna_wzor': ('poly_wool_herringbone', 0.5, dict(base_color=[0.70, 0.55, 0.40, 1]), ('normal', 'roughness')),
}


def _ok(r, co):
    if r.get('status') != 'success':
        raise RuntimeError(f'{co}: {json.dumps(r)[:500]}')
    return r['result']


def utworz_wszystkie():
    for nazwa, s in PLASKIE.items():
        _ok(call('create_pbr_material', material_name=nazwa, settings=s, reuse_existing=True), nazwa)
    for nazwa, (asset, rozmiar, s, kanaly) in TEKSTUROWANE.items():
        _ok(call('create_pbr_material', material_name=nazwa, settings=s, reuse_existing=True), nazwa)
        if isinstance(kanaly, dict):
            tex = kanaly
        else:
            tex = {k: v for k, v in TEKSTURY[asset].items() if kanaly is None or k in kanaly}
        wynik = _ok(call('apply_pbr_texture_set', material_name=nazwa, textures=tex), nazwa)
        _ok(call('configure_texture_mapping', material_name=nazwa, texture_node_names=list(wynik['nodes'].values()),
                 settings={'coordinate_source': 'OBJECT', 'object_name': 'Sciany', 'projection': 'BOX',
                           'projection_blend': 0.2, 'scale': [1 / rozmiar] * 3}), nazwa)
    _ok(call('configure_pbr_material', material_name='Tynk_sciany', patch={'base_color': [0.91, 0.88, 0.83, 1]}), 'Tynk')
