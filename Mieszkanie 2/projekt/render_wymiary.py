import sys
import os
import bpy

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, '..', 'rendery', 'wymiary')
os.makedirs(OUT, exist_ok=True)

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
TYLKO = set(argv)

sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading
sh.color_type = 'MATERIAL'
sc.display.render_aa = '16'
sc.view_settings.view_transform = 'Standard'
sc.world.color = (1, 1, 1)
sc.render.film_transparent = False
sc.render.image_settings.file_format = 'PNG'

kol = bpy.data.collections


def widoczne(nazwy_wl):
    for c in kol:
        if c.name.startswith('Elew_') or c.name == 'Rzut_wymiary':
            c.hide_render = c.name not in nazwy_wl
    kol['V2_Sufit'].hide_render = True


def render(cam, plik, rx, ry, flat, cavity=False, shadow=False, outline=True):
    if TYLKO and plik not in TYLKO:
        return
    sc.camera = bpy.data.objects[cam]
    sc.render.resolution_x, sc.render.resolution_y = rx, ry
    sc.render.resolution_percentage = 100
    sh.light = 'FLAT' if flat else 'STUDIO'
    sh.show_cavity = cavity
    sh.cavity_type = 'BOTH'
    sh.show_shadows = shadow
    sh.shadow_intensity = 0.35
    sh.show_object_outline = outline
    sh.object_outline_color = (0.1, 0.1, 0.1)
    sc.render.filepath = os.path.join(OUT, plik)
    bpy.ops.render.render(write_still=True)
    print('RENDER', plik)


mat_sc = bpy.data.materials['V2_sciana']
kol_rzut = bpy.data.materials.get('V2_sciana_rzut') or bpy.data.materials.new('V2_sciana_rzut')
kol_rzut.diffuse_color = (0.16, 0.16, 0.17, 1)

for ob in kol['V2_Sciany'].objects:
    ob.data.materials[0] = kol_rzut
widoczne({'Rzut_wymiary'})
kol['V2_Instalacje'].hide_render = True
kol['V2_Podciagi'].hide_render = True
render('Kam_rzut', '00_rzut_wymiary.png', 3300, 3600, flat=True, outline=False)
kol['V2_Instalacje'].hide_render = False
kol['V2_Podciagi'].hide_render = False
for ob in kol['V2_Sciany'].objects:
    ob.data.materials[0] = mat_sc

for c in list(kol):
    if c.name.startswith('Elew_'):
        eid = c.name[5:]
        widoczne({c.name})
        render('Kam_elew_' + eid, f'elewacja_{eid}.png', 3200, 2000, flat=True, cavity=False, shadow=False, outline=False)

widoczne(set())
sc.render.engine = 'CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'CUDA'
prefs.get_devices()
for d in prefs.devices:
    d.use = d.type == 'CUDA'
sc.cycles.device = 'GPU'
sc.cycles.samples = 48
sc.cycles.use_denoising = True
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'
w = sc.world
w.use_nodes = True
bg = w.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (0.92, 0.94, 0.97, 1)
bg.inputs['Strength'].default_value = 0.9
sd = bpy.data.lights.new('Slonce_wym', 'SUN')
sd.energy = 3.2
sd.angle = 0.08
sd.color = (1.0, 0.95, 0.88)
so = bpy.data.objects.new('Slonce_wym', sd)
so.rotation_euler = (0.72, 0.18, 2.4)
sc.collection.objects.link(so)
for ob in kol['V2_Sciany'].objects:
    ob.data.materials[0] = mat_sc
mat_sc.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.86, 0.85, 0.82, 1)
for cam, plik in (('Kam_3D_pd_zach', '3D_pd_zach.png'), ('Kam_3D_pd_wsch', '3D_pd_wsch.png'),
                  ('Kam_3D_pn_wsch', '3D_pn_wsch.png'), ('Kam_3D_pn_zach', '3D_pn_zach.png'),
                  ('Kam_3D_lazienka', '3D_lazienka.png'), ('Kam_3D_kuchnia', '3D_kuchnia.png')):
    render(cam, plik, 2400, 1600, flat=False, cavity=False, shadow=False, outline=False)
