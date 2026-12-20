import math
import os
import bpy
import bmesh
from mathutils import Vector
import bl_lib as L

TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tekstury')
TEX = os.path.abspath(TEX)


def _bsdf(m):
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get('Principled BSDF')
    return nt, b


def pbr(nazwa, kolor, rough=0.5, metal=0.0, coat=0.0, transm=0.0, sheen=0.0, emis=0.0, emis_kolor=None,
        alpha=1.0, ior=1.45, sss=0.0):
    m = bpy.data.materials.get(nazwa) or bpy.data.materials.new(nazwa)
    nt, b = _bsdf(m)
    b.inputs['Base Color'].default_value = (*kolor, 1.0)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Transmission Weight'].default_value = transm
    b.inputs['Sheen Weight'].default_value = sheen
    b.inputs['IOR'].default_value = ior
    b.inputs['Subsurface Weight'].default_value = sss
    if emis > 0:
        b.inputs['Emission Color'].default_value = (*(emis_kolor or kolor), 1.0)
        b.inputs['Emission Strength'].default_value = emis
    if alpha < 1.0:
        b.inputs['Alpha'].default_value = alpha
    m.diffuse_color = (*kolor, alpha)
    return m


def _wektor(nt, skala, rot_z=0.0, os2d=None):
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1 / skala, 1 / skala, 1 / skala)
    mp.inputs['Rotation'].default_value = (0, 0, rot_z)
    if os2d is None:
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        return mp.outputs['Vector']
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    com = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    a, b = os2d
    nt.links.new(sep.outputs[a], com.inputs['X'])
    nt.links.new(sep.outputs[b], com.inputs['Y'])
    nt.links.new(com.outputs['Vector'], mp.inputs['Vector'])
    return mp.outputs['Vector']


def _obraz(nt, sciezka, wektor, kolorowy=True, box=True):
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(sciezka, check_existing=True)
    if not kolorowy:
        t.image.colorspace_settings.name = 'Non-Color'
    if box:
        t.projection = 'BOX'
        t.projection_blend = 0.3
    nt.links.new(wektor, t.inputs['Vector'])
    return t


def tex(nazwa, folder, diff, skala, rough_img=None, nor_img=None, tint=None, rough=None, nor_moc=0.6,
        rot_z=0.0, coat=0.0, jasnosc=1.0, sheen=0.0, os2d=None, szary=False):
    m = bpy.data.materials.get(nazwa) or bpy.data.materials.new(nazwa)
    nt, b = _bsdf(m)
    for n in list(nt.nodes):
        if n.type not in ('BSDF_PRINCIPLED', 'OUTPUT_MATERIAL'):
            nt.nodes.remove(n)
    w = _wektor(nt, skala, rot_z, os2d)
    box = os2d is None
    d = _obraz(nt, os.path.join(TEX, folder, diff), w, box=box)
    kol_out = d.outputs['Color']
    if szary:
        bw = nt.nodes.new('ShaderNodeRGBToBW')
        nt.links.new(kol_out, bw.inputs['Color'])
        mr = nt.nodes.new('ShaderNodeMapRange')
        mr.inputs['To Min'].default_value = 0.72
        mr.inputs['To Max'].default_value = 1.25
        nt.links.new(bw.outputs['Val'], mr.inputs['Value'])
        kol_out = mr.outputs['Result']
    if tint is not None or jasnosc != 1.0:
        mx = nt.nodes.new('ShaderNodeMix')
        mx.data_type = 'RGBA'
        mx.blend_type = 'MULTIPLY'
        mx.inputs['Factor'].default_value = 1.0
        t = tint or (1, 1, 1)
        mx.inputs['B'].default_value = (t[0] * jasnosc, t[1] * jasnosc, t[2] * jasnosc, 1)
        nt.links.new(kol_out, mx.inputs['A'])
        kol_out = mx.outputs['Result']
    nt.links.new(kol_out, b.inputs['Base Color'])
    if rough_img:
        r = _obraz(nt, os.path.join(TEX, folder, rough_img), w, kolorowy=False, box=box)
        nt.links.new(r.outputs['Color'], b.inputs['Roughness'])
    if rough is not None:
        b.inputs['Roughness'].default_value = rough
    if nor_img:
        nn = _obraz(nt, os.path.join(TEX, folder, nor_img), w, kolorowy=False, box=box)
        nm = nt.nodes.new('ShaderNodeNormalMap')
        nm.inputs['Strength'].default_value = nor_moc
        nt.links.new(nn.outputs['Color'], nm.inputs['Color'])
        nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Sheen Weight'].default_value = sheen
    m.diffuse_color = (*(tint or (0.6, 0.5, 0.4)), 1)
    return m


def zellige(nazwa, os2d, kolor1, kolor2, fuga=(0.80, 0.78, 0.72), szer=0.15, wys=0.075, szum=0.45, rough=0.08, coat=0.6):
    m = bpy.data.materials.get(nazwa) or bpy.data.materials.new(nazwa)
    nt, b = _bsdf(m)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    com = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    nt.links.new(sep.outputs[os2d[0]], com.inputs['X'])
    nt.links.new(sep.outputs[os2d[1]], com.inputs['Y'])
    br = nt.nodes.new('ShaderNodeTexBrick')
    br.offset = 0.5
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = szer
    br.inputs['Row Height'].default_value = wys
    br.inputs['Mortar Size'].default_value = 0.0025
    br.inputs['Mortar Smooth'].default_value = 0.3
    br.inputs['Bias'].default_value = 0.0
    br.inputs['Color1'].default_value = (*kolor1, 1)
    br.inputs['Color2'].default_value = (*kolor2, 1)
    br.inputs['Mortar'].default_value = (*fuga, 1)
    nt.links.new(com.outputs['Vector'], br.inputs['Vector'])
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 9.0
    nz.inputs['Detail'].default_value = 4.0
    nt.links.new(com.outputs['Vector'], nz.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    mx.blend_type = 'OVERLAY'
    mx.inputs['Factor'].default_value = szum
    nt.links.new(br.outputs['Color'], mx.inputs['A'])
    nt.links.new(nz.outputs['Color'], mx.inputs['B'])
    nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.25
    bump.inputs['Distance'].default_value = 0.002
    mm = nt.nodes.new('ShaderNodeMath')
    mm.operation = 'ADD'
    mm.inputs[1].default_value = 0.0
    nt.links.new(nz.outputs['Fac'], mm.inputs[0])
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    nt.links.new(br.outputs['Fac'], mul.inputs[0])
    mul.inputs[1].default_value = -1.0
    sm = nt.nodes.new('ShaderNodeMath')
    sm.operation = 'ADD'
    nt.links.new(mm.outputs[0], sm.inputs[0])
    nt.links.new(mul.outputs[0], sm.inputs[1])
    nt.links.new(sm.outputs[0], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = 0.05
    m.diffuse_color = (*kolor1, 1)
    return m


def paski(nazwa, os_, okres, kolor1, kolor2, udzial=0.5, folder='rough_linen', nor='rough_linen_nor_gl_2k.jpg'):
    m = bpy.data.materials.get(nazwa) or bpy.data.materials.new(nazwa)
    nt, b = _bsdf(m)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 60.0
    nz.inputs['Detail'].default_value = 2.0
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    dz = nt.nodes.new('ShaderNodeMath')
    dz.operation = 'MULTIPLY_ADD'
    nt.links.new(nz.outputs['Fac'], dz.inputs[0])
    dz.inputs[1].default_value = 0.012
    nt.links.new(sep.outputs[os_], dz.inputs[2])
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'DIVIDE'
    nt.links.new(dz.outputs[0], mul.inputs[0])
    mul.inputs[1].default_value = okres
    fr = nt.nodes.new('ShaderNodeMath')
    fr.operation = 'FRACT'
    nt.links.new(mul.outputs[0], fr.inputs[0])
    gt = nt.nodes.new('ShaderNodeMath')
    gt.operation = 'GREATER_THAN'
    nt.links.new(fr.outputs[0], gt.inputs[0])
    gt.inputs[1].default_value = udzial
    mx = nt.nodes.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    mx.inputs['A'].default_value = (*kolor1, 1)
    mx.inputs['B'].default_value = (*kolor2, 1)
    nt.links.new(gt.outputs[0], mx.inputs['Factor'])
    nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    w = _wektor(nt, 0.25)
    nn = _obraz(nt, os.path.join(TEX, folder, nor), w, kolorowy=False)
    nm = nt.nodes.new('ShaderNodeNormalMap')
    nm.inputs['Strength'].default_value = 1.0
    nt.links.new(nn.outputs['Color'], nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.95
    b.inputs['Sheen Weight'].default_value = 0.4
    m.diffuse_color = (*kolor1, 1)
    return m


def obraz_mat(nazwa, sciezka, rough=0.6, emis=0.0):
    m = bpy.data.materials.get(nazwa) or bpy.data.materials.new(nazwa)
    nt, b = _bsdf(m)
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(sciezka, check_existing=True)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    if emis > 0:
        nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = emis
    b.inputs['Roughness'].default_value = rough
    return m


def obrot(s, cx, cy, profil, n=40, z0=0.0, fale=0, fala_amp=0.0):
    b = len(s.v)
    pierscienie = []
    for (r, z) in profil:
        idx = []
        if r < 1e-6:
            idx = [len(s.v)]
            s.v.append((cx, cy, z0 + z))
        else:
            for i in range(n):
                t = 2 * math.pi * i / n
                rr = r * (1 + (fala_amp * (1 if i % 2 == 0 else -1) if fale else 0))
                s.v.append((cx + rr * math.cos(t), cy + rr * math.sin(t), z0 + z))
                idx.append(len(s.v) - 1)
        pierscienie.append(idx)
    for a, c in zip(pierscienie[:-1], pierscienie[1:]):
        if len(a) == 1 and len(c) == 1:
            continue
        if len(a) == 1:
            for i in range(n):
                s.f.append((a[0], c[i], c[(i + 1) % n]))
        elif len(c) == 1:
            for i in range(n):
                s.f.append((a[i], c[0], a[(i + 1) % n]))
        else:
            for i in range(n):
                j = (i + 1) % n
                s.f.append((a[i], c[i], c[j], a[j]))
    return b


def obiekt(s, nazwa, mat, kol, bevel=0.0, seg=3, gladki=None, mats=None):
    ob = s.obiekt(nazwa, mat, kol, gladki=bool(gladki))
    if ob is None:
        return None
    if bevel > 0:
        md = ob.modifiers.new('Bevel', 'BEVEL')
        md.width = bevel
        md.segments = seg
        md.limit_method = 'ANGLE'
        md.angle_limit = math.radians(40)
        md.harden_normals = True
        for p in ob.data.polygons:
            p.use_smooth = True
    return ob


def box(nazwa, mat, kol, x0, x1, y0, y1, z0, z1, bevel=0.0, seg=3):
    s = L.Siatka()
    s.box(x0, x1, y0, y1, z0, z1)
    return obiekt(s, nazwa, mat, kol, bevel=bevel, seg=seg)


def plaszczyzna_uv(nazwa, mat, kol, srodek, u, v, w, h):
    me = bpy.data.meshes.new(nazwa)
    c, u, v = Vector(srodek), Vector(u).normalized(), Vector(v).normalized()
    pts = [c - u * w / 2 - v * h / 2, c + u * w / 2 - v * h / 2, c + u * w / 2 + v * h / 2, c - u * w / 2 + v * h / 2]
    me.from_pydata([tuple(p) for p in pts], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, co in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = co
    ob = bpy.data.objects.new(nazwa, me)
    ob.data.materials.append(mat)
    kol.objects.link(ob)
    return ob


def swiatlo_punkt(nazwa, kol, loc, moc, kolor=(1.0, 0.78, 0.55), r=0.05, typ='POINT', rozmiar=None, rot=None, ksztalt=None):
    ld = bpy.data.lights.new(nazwa, typ)
    ld.energy = moc
    ld.color = kolor
    if typ in ('POINT', 'SPOT'):
        ld.shadow_soft_size = r
    if typ == 'AREA':
        ld.shape = ksztalt or 'RECTANGLE'
        ld.size = rozmiar[0]
        ld.size_y = rozmiar[1]
    ob = bpy.data.objects.new(nazwa, ld)
    ob.location = loc
    if rot:
        ob.rotation_euler = rot
    kol.objects.link(ob)
    return ob
