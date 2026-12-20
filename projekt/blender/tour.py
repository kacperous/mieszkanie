import math
import os
import sys
import time

FPS = 24
OKO = 1.6
UJECIA = [
    dict(nazwa='przedpokoj', s=5, lens=16, p=[(4.55, 0.45), (4.35, 1.55)], cel=[(4.45, 2.43, 1.35), (2.3, 1.0, 1.25)]),
    dict(nazwa='kuchnia', s=5, lens=16, p=[(5.55, 2.05), (5.95, 1.6)], cel=[(7.7, 0.5, 1.1), (7.4, 3.0, 0.95)]),
    dict(nazwa='salon', s=6, lens=16, p=[(5.95, 3.55), (6.35, 6.3)], cel=[(7.6, 4.85, 0.7), (5.29, 4.85, 1.05)]),
    dict(nazwa='biuro', s=5, lens=16, p=[(4.75, 3.6), (4.35, 4.15)], cel=[(5.15, 5.6, 1.45), (3.9, 6.9, 1.05)]),
    dict(nazwa='sypialnia', s=5, lens=16, p=[(2.65, 3.6), (2.7, 6.55)], cel=[(0.2, 5.6, 0.95), (0.3, 4.1, 1.25)]),
    dict(nazwa='lazienka', s=4, lens=14, p=[(1.75, 1.35), (1.7, 1.75)], cel=[(0.3, 0.95, 0.6), (0.45, 2.75, 1.15)]),
]


def _gladko(t):
    return t * t * (3 - 2 * t)


def _rotacja(poz, cel):
    dx, dy, dz = (c - p for c, p in zip(cel, poz))
    return [math.atan2(math.hypot(dx, dy), -dz), 0.0, math.atan2(dy, dx) - math.pi / 2]


def _lerp(a, b, t):
    return [u + (v - u) * t for u, v in zip(a, b)]


def klatki():
    wynik = []
    for u in UJECIA:
        n = u['s'] * FPS
        r0 = _rotacja((*u['p'][0], OKO), u['cel'][0])
        r1 = _rotacja((*u['p'][1], OKO), u['cel'][1])
        r1[2] = r0[2] + (r1[2] - r0[2] + math.pi) % (2 * math.pi) - math.pi
        for i in range(n):
            t = _gladko(i / (n - 1))
            poz = (*_lerp(u['p'][0], u['p'][1], t), OKO)
            wynik.append((poz, _lerp(r0, r1, t), u['lens']))
    return wynik


def ustaw_animacje():
    from bl import call
    from wyslij import _ok
    call('remove_scene_objects', object_names=['Kam_tour'], confirm_remove=True)
    k = klatki()
    _ok(call('create_camera', scene_name='Scene', collection_name='Kamery_Swiatlo', name='Kam_tour', location=list(k[0][0]),
             rotation_euler=k[0][1], optics=dict(lens=16, clip_start=0.05)), 'kamera')
    for i in range(0, len(k), 400):
        _ok(call('keyframe_object_transform', interpolation='LINEAR', keyframes=[
            dict(object_name='Kam_tour', frame=f + 1, location=list(p), rotation_euler=r)
            for f, (p, r, _) in enumerate(k[i:i + 400], start=i)]), f'klucze {i}')
    _ok(call('set_scene_camera', scene_name='Scene', camera_name='Kam_tour'), 'aktywna')


def renderuj(katalog, od=1, do=None, rx=960, ry=540, probki=24, krok=1):
    from bl import call
    from wyslij import _ok
    _ok(call('configure_render_settings', scene_name='Scene', patch=dict(
        engine='CYCLES', resolution_x=rx, resolution_y=ry, resolution_percentage=100, fps=FPS,
        frame_start=1, frame_end=len(klatki()),
        cycles=dict(samples=probki, use_denoising=True, use_adaptive_sampling=True))), 'ustawienia')
    katalog = os.path.abspath(katalog)
    os.makedirs(katalog, exist_ok=True)
    for f in range(od, (do or len(klatki())) + 1, krok):
        plik = os.path.join(katalog, f'{f:04d}.png')
        if os.path.exists(plik):
            continue
        t = time.time()
        _ok(call('render_scene', scene_name='Scene', filepath=plik, frame=f, confirm_render=True, confirm_overwrite=True), f'klatka {f}')
        print(f, round(time.time() - t, 1), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'animacja':
        ustaw_animacje()
    else:
        a = [int(v) for v in sys.argv[3:]]
        renderuj(sys.argv[2], *a)
