import json
import sys
import time
from bl import call
from wyslij import _ok


def renderuj(kamera, bez_stropu, rx, ry, plik, probki=48):
    _ok(call('configure_render_settings', scene_name='Scene', patch=dict(
        engine='CYCLES', resolution_x=rx, resolution_y=ry, resolution_percentage=100,
        cycles=dict(samples=probki, use_denoising=True, use_adaptive_sampling=True))), 'ustawienia')
    _ok(call('manage_scene_collections', action='SET_VISIBILITY', collection_name='Strop', hide_render=bez_stropu), 'strop')
    _ok(call('manage_scene_collections', action='SET_VISIBILITY', collection_name='Opisy', hide_render=True), 'opisy')
    _ok(call('set_scene_camera', scene_name='Scene', camera_name=kamera), 'kamera')
    t = time.time()
    _ok(call('render_scene', scene_name='Scene', filepath=plik, confirm_render=True, confirm_overwrite=True), 'render')
    return round(time.time() - t, 1)


if __name__ == '__main__':
    a = sys.argv
    print(renderuj(a[1], a[2] == '1', int(a[3]), int(a[4]), a[5], int(a[6]) if len(a) > 6 else 48), 's')
