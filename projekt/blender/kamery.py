from bl import call
from wyslij import _ok

KAMERY = {
    'Kam_jadalnia_ref': dict(location=[5.55, 5.6, 1.45], look_at_point=[7.3, 1.3, 1.05], optics=dict(lens=18)),
    'Kam_salon_kanapa': dict(location=[6.45, 6.85, 1.45], look_at_point=[7.8, 4.2, 0.8], optics=dict(lens=17)),
    'Kam_przedpokoj': dict(location=[2.4, 2.5, 1.5], look_at_point=[4.2, 0.0, 1.15], optics=dict(lens=17)),
    'Kam_salon_tv': dict(location=[7.5, 6.75, 1.35], look_at_point=[5.3, 4.6, 0.95], optics=dict(lens=17)),
    'Kam_sypialnia_lozko': dict(location=[2.9, 6.8, 1.6], look_at_point=[0.3, 4.6, 0.8], optics=dict(lens=17)),
    'Kam_biuro_mapa': dict(location=[3.75, 3.85, 1.55], look_at_point=[5.15, 6.2, 1.2], optics=dict(lens=17)),
}


def utworz(nazwy=None):
    for n, p in KAMERY.items():
        if nazwy and n not in nazwy:
            continue
        call('remove_scene_objects', object_names=[n], confirm_remove=True)
        _ok(call('create_camera', scene_name='Scene', collection_name='Kamery_Swiatlo', name=n, **p), n)


if __name__ == '__main__':
    utworz()
