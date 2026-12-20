import sys
import os
import bpy

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, '..', 'rendery', 'meble')

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PODGLAD = 'podglad' in argv
TYLKO = {a for a in argv if a != 'podglad'}
if PODGLAD:
    OUT = os.path.join(OUT, 'podglad')
os.makedirs(OUT, exist_ok=True)

sc = bpy.context.scene
sc.render.engine = 'CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'CUDA'
prefs.get_devices()
for d in prefs.devices:
    d.use = d.type == 'CUDA'
sc.cycles.device = 'GPU'
sc.cycles.samples = 40 if PODGLAD else 96
sc.cycles.adaptive_threshold = 0.02
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.cycles.diffuse_bounces = 4
sc.cycles.glossy_bounces = 4
sc.cycles.transmission_bounces = 8
sc.cycles.transparent_max_bounces = 16
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.cycles.sample_clamp_indirect = 8.0
sc.cycles.blur_glossy = 1.0
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.image_settings.file_format = 'PNG'
sc.render.film_transparent = False

WARIANT = ''
kol = bpy.data.collections
sufit = kol['V2_Sufit']

WNETRZA = [
    ('R_salon', '01_salon.png', 0.55),
    ('R_salon_tv', '02_salon_tv.png', 0.6),
    ('R_kuchnia', '03_kuchnia.png', 0.65),
    ('R_przedpokoj', '04_przedpokoj.png', 0.8),
    ('R_sypialnia', '05_sypialnia.png', 0.6),
    ('R_sypialnia_szafa', '06_sypialnia_szafa.png', 0.6),
    ('R_lazienka', '07_lazienka.png', 0.75),
    ('R_lazienka_wc', '08_lazienka_wc_pralka.png', 0.75),
]
PRZEKROJE = [
    ('Kam_3D_pd_zach', '20_3D_pd_zach.png'),
    ('Kam_3D_pd_wsch', '21_3D_pd_wsch.png'),
    ('Kam_3D_pn_wsch', '22_3D_pn_wsch.png'),
    ('Kam_3D_pn_zach', '23_3D_pn_zach.png'),
    ('Kam_rzut', '24_rzut_meble.png'),
]


UKRYJ = {
    'R_kuchnia': ['Lampa_SKURUP_aneks'],
    'R_lazienka': ['Skrzydlo_Drzwi_lazienka'],
    'R_lazienka_wc': ['Skrzydlo_Drzwi_lazienka'],
    'R_sypialnia': ['Skrzydlo_Drzwi_sypialnia'],
}


def ukryj(nazwy, stan):
    for n in nazwy:
        ob = bpy.data.objects.get(n)
        if ob is None:
            continue
        for o in [ob] + list(ob.children_recursive):
            o.hide_render = stan


def render(cam, plik, rx, ry, ekspozycja):
    if TYLKO and plik not in TYLKO and cam not in TYLKO:
        return
    if WARIANT:
        plik = plik[:2] + WARIANT.lower() + plik[2:]
    ukryj(UKRYJ.get(cam, []), True)
    sc.camera = bpy.data.objects[cam]
    sc.render.resolution_x, sc.render.resolution_y = rx, ry
    sc.render.resolution_percentage = 50 if PODGLAD else 100
    sc.view_settings.exposure = ekspozycja
    sc.render.filepath = os.path.join(OUT, plik)
    bpy.ops.render.render(write_still=True)
    if sc.render.film_transparent:
        import subprocess
        subprocess.run(['python3', '-c', 'import sys;from PIL import Image;im=Image.open(sys.argv[1]).convert("RGBA");t=Image.new("RGBA",im.size,(241,239,235,255));t.alpha_composite(im);t.convert("RGB").save(sys.argv[1])',
                        sc.render.filepath], check=True)
    ukryj(UKRYJ.get(cam, []), False)
    print('RENDER', plik, flush=True)


sufit.hide_render = False
for cam, plik, eks in WNETRZA:
    render(cam, plik, 1800, 1200, eks)

sufit.hide_render = True
sc.render.film_transparent = True
sc.render.use_simplify = True
sc.render.simplify_subdivision_render = 1
sc.cycles.texture_limit_render = '1024'
kol['M_Otoczenie'].hide_render = True
for ob in bpy.data.objects:
    if ob.type == 'LIGHT' and ob.data.type == 'AREA' and ob.data.cycles.is_portal:
        ob.hide_render = True
for cam, plik in PRZEKROJE:
    if cam == 'Kam_rzut':
        render(cam, plik, 2200, 2400, 0.0)
    else:
        render(cam, plik, 2400, 1600, 0.0)
