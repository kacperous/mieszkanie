import sys
import os
import math
import glob
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
from mathutils import Vector, Matrix, Euler
import wymiary as W
import bl_lib as L
import meble_lib as ML

TU = os.path.dirname(os.path.abspath(__file__))
WEJSCIE = os.path.join(TU, 'mieszkanie_v2.blend')
PLIK = os.path.join(TU, 'mieszkanie_v2_meble.blend')
OBRAZY = os.path.join(TU, 'obrazy')
ASSETS = os.path.join(TU, 'assets')
H = W.H
RND = random.Random(7)
M = {}
CIEPLE = (1.0, 0.74, 0.48)


def materialy():
    M['sciana'] = ML.pbr('M_sciana', (0.80, 0.77, 0.71), rough=0.92)
    M['szalwia'] = ML.pbr('M_sciana_szalwia', (0.30, 0.34, 0.24), rough=0.92)
    M['sufit'] = ML.pbr('M_sufit', (0.85, 0.84, 0.82), rough=0.95)
    M['jodelka'] = ML.tex('M_jodelka', 'herringbone_parquet', 'cieply_diff_2k.jpg', 1.6,
                          rough_img='mat_rough_2k.jpg', nor_img='herringbone_parquet_nor_gl_2k.jpg', nor_moc=0.4,
                          tint=(1.0, 0.92, 0.80), coat=0.05)
    orz = dict(rough_img='walnut_veneer_rough_2k.jpg', nor_img='walnut_veneer_nor_gl_2k.jpg', nor_moc=0.25)
    M['orzech'] = ML.tex('M_orzech', 'walnut_veneer', 'ciemny_diff_2k.jpg', 0.9, tint=(0.86, 0.58, 0.40), coat=0.08, **orz)
    M['orzech_j'] = ML.tex('M_orzech_jasny', 'walnut_veneer', 'ciemny_diff_2k.jpg', 0.9, tint=(1.0, 0.70, 0.48), coat=0.05, **orz)
    M['ciemny_braz'] = ML.tex('M_ciemny_braz', 'walnut_veneer', 'ciemny_diff_2k.jpg', 0.9, tint=(0.50, 0.33, 0.22), coat=0.05, **orz)
    dab = dict(rough_img='white_oak_veneer_rough_2k.jpg', nor_img='white_oak_veneer_nor_gl_2k.jpg', nor_moc=0.2)
    M['dab'] = ML.tex('M_dab', 'white_oak_veneer', 'white_oak_veneer_diff_2k.jpg', 0.8, tint=(0.92, 0.80, 0.64), **dab)
    M['dab_tonstad'] = ML.tex('M_dab_tonstad', 'white_oak_veneer', 'white_oak_veneer_diff_2k.jpg', 0.8, tint=(0.72, 0.52, 0.34), coat=0.05, **dab)
    M['marmur'] = ML.tex('M_marmur', 'marble_01', 'marble_01_diff_2k.jpg', 1.0, rough_img='marble_01_rough_2k.jpg',
                         nor_img='marble_01_nor_gl_2k.jpg', nor_moc=0.1, tint=(1.0, 0.98, 0.95), rough=0.18, coat=0.4)
    M['terrazzo'] = ML.tex('M_terrazzo', 'terrazzo_tiles', 'terrazzo_tiles_diff_2k.jpg', 1.2,
                           rough_img='terrazzo_tiles_rough_2k.jpg', nor_img='terrazzo_tiles_nor_gl_2k.jpg', nor_moc=0.3,
                           tint=(1.0, 0.96, 0.90))
    lin = dict(nor_img='rough_linen_nor_gl_2k.jpg', nor_moc=0.8, rough=0.9, sheen=0.4, szary=True)
    M['sofa'] = ML.tex('M_sofa_fridtuna', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.12, tint=(0.80, 0.72, 0.60),
                       nor_img='rough_linen_nor_gl_2k.jpg', nor_moc=1.2, rough=0.95, sheen=0.6, szary=True)
    M['boucle'] = ML.tex('M_boucle', 'wool_boucle', 'wool_boucle_diff_2k.jpg', 0.15, rough_img='wool_boucle_rough_2k.jpg',
                         nor_img='wool_boucle_nor_gl_2k.jpg', nor_moc=1.2, tint=(0.82, 0.76, 0.64), sheen=0.5, szary=True)
    M['len_bialy'] = ML.tex('M_len_bialy', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.86, 0.83, 0.76), **lin)
    M['len_owies'] = ML.tex('M_len_owies', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.70, 0.58, 0.42), **lin)
    M['len_oliwka'] = ML.tex('M_len_oliwka', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.26, 0.30, 0.14), **lin)
    M['len_rdza'] = ML.tex('M_len_rdza', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.55, 0.20, 0.08), **lin)
    M['zaslona'] = ML.tex('M_zaslona', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.82, 0.74, 0.60), **lin)
    zb = M['zaslona'].node_tree.nodes['Principled BSDF']
    zb.inputs['Transmission Weight'].default_value = 0.25
    M['welna'] = ML.tex('M_welna', 'poly_wool_herringbone', 'poly_wool_herringbone_diff_2k.jpg', 0.4,
                        nor_img='poly_wool_herringbone_nor_gl_2k.jpg', nor_moc=0.8, tint=(0.78, 0.68, 0.54), rough=0.95, szary=True)
    M['juta'] = ML.tex('M_juta', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.10, nor_img='rough_linen_nor_gl_2k.jpg',
                       nor_moc=1.5, tint=(0.50, 0.37, 0.20), rough=0.95, szary=True)
    M['rattan'] = ML.tex('M_rattan', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.04, nor_img='rough_linen_nor_gl_2k.jpg',
                         nor_moc=2.0, tint=(0.52, 0.32, 0.13), rough=0.6, szary=True)
    m = bpy.data.materials.get('M_plecionka') or bpy.data.materials.new('M_plecionka')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ch = nt.nodes.new('ShaderNodeTexChecker')
    ch.inputs['Scale'].default_value = 160.0
    ch.inputs['Color1'].default_value = (0.55, 0.36, 0.15, 1)
    ch.inputs['Color2'].default_value = (0.03, 0.025, 0.02, 1)
    nt.links.new(tc.outputs['Object'], ch.inputs['Vector'])
    nt.links.new(ch.outputs['Color'], b.inputs['Base Color'])
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.6
    nt.links.new(ch.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.6
    m.diffuse_color = (0.5, 0.35, 0.15, 1)
    M['plecionka'] = m
    M['dywan_pasy'] = ML.paski('M_dywan_pasy', 'X', 0.14, (0.80, 0.76, 0.68), (0.02, 0.018, 0.016), 0.55)
    M['welur_zielony'] = ML.pbr('M_welur_zielony', (0.02, 0.075, 0.04), rough=0.55, sheen=1.0)
    M['welur_musztarda'] = ML.pbr('M_welur_musztarda', (0.50, 0.28, 0.04), rough=0.6, sheen=1.0)
    M['mosiadz'] = ML.pbr('M_mosiadz', (0.82, 0.60, 0.30), rough=0.28, metal=1.0)
    M['czarny'] = ML.pbr('M_czarny_mat', (0.018, 0.017, 0.016), rough=0.45)
    M['czarne_drewno'] = ML.pbr('M_czarne_drewno', (0.02, 0.018, 0.016), rough=0.35, coat=0.3)
    M['grafit'] = ML.pbr('M_grafit', (0.06, 0.06, 0.065), rough=0.5)
    M['szarozielony'] = ML.pbr('M_szarozielony', (0.12, 0.17, 0.13), rough=0.4)
    M['chrom'] = ML.pbr('M_chrom', (0.92, 0.92, 0.92), rough=0.08, metal=1.0)
    M['stal'] = ML.pbr('M_stal', (0.75, 0.74, 0.72), rough=0.3, metal=1.0)
    M['szklo'] = ML.pbr('M_szklo', (0.95, 0.98, 0.97), rough=0.0, transm=1.0, ior=1.5)
    M['szklo_cien'] = ML.pbr('M_szklo_lazienka', (0.90, 0.96, 0.95), rough=0.0, alpha=0.12)
    M['lustro'] = ML.pbr('M_lustro', (0.95, 0.95, 0.95), rough=0.0, metal=1.0)
    M['ekran'] = ML.pbr('M_ekran', (0.004, 0.004, 0.005), rough=0.05, coat=1.0)
    M['ceramika'] = ML.pbr('M_ceramika', (0.88, 0.87, 0.85), rough=0.08, coat=0.8)
    M['kompozyt'] = ML.pbr('M_kompozyt_bialy', (0.80, 0.79, 0.76), rough=0.5)
    M['kompozyt_ciemny'] = ML.pbr('M_kompozyt_cien', (0.45, 0.44, 0.42), rough=0.6)
    M['ceramika_kremowa'] = ML.pbr('M_ceramika_krem', (0.75, 0.68, 0.56), rough=0.4)
    M['terakota'] = ML.pbr('M_terakota', (0.50, 0.20, 0.09), rough=0.75)
    M['agd'] = ML.pbr('M_agd_biale', (0.82, 0.82, 0.81), rough=0.25, coat=0.4)
    M['czarne_szklo'] = ML.pbr('M_czarne_szklo', (0.008, 0.008, 0.009), rough=0.04, coat=1.0)
    M['biel_drzwi'] = ML.pbr('M_drzwi_biale', (0.82, 0.81, 0.78), rough=0.35)
    M['papier'] = ML.pbr('M_papier_lampa', (0.96, 0.88, 0.74), rough=0.9, emis=1.6, emis_kolor=CIEPLE, transm=0.3)
    M['opal'] = ML.pbr('M_szklo_opal', (0.95, 0.92, 0.86), rough=0.3, emis=2.2, emis_kolor=CIEPLE)
    M['led'] = ML.pbr('M_led', (1.0, 0.8, 0.6), emis=8.0, emis_kolor=CIEPLE)
    M['materac'] = ML.pbr('M_materac', (0.86, 0.85, 0.82), rough=0.9)
    M['filc'] = ML.pbr('M_filc_czarny', (0.02, 0.02, 0.02), rough=1.0)
    M['trawa'] = ML.pbr('M_trawa', (0.10, 0.18, 0.06), rough=1.0)
    M['beton'] = ML.pbr('M_beton', (0.45, 0.44, 0.42), rough=0.9)
    zg = dict(fuga=(0.55, 0.53, 0.48), szer=0.20, wys=0.065, szum=0.35)
    M['zellige_x'] = ML.zellige('M_zellige_x', ('X', 'Z'), (0.010, 0.042, 0.024), (0.018, 0.062, 0.036), **zg)
    M['zellige_y'] = ML.zellige('M_zellige_y', ('Y', 'Z'), (0.010, 0.042, 0.024), (0.018, 0.062, 0.036), **zg)
    tw = dict(fuga=(0.66, 0.60, 0.50), szum=0.12, rough=0.35, coat=0.15)
    M['trawertyn_x'] = ML.zellige('M_trawertyn_x', ('X', 'Z'), (0.56, 0.48, 0.38), (0.60, 0.52, 0.41), szer=0.60, wys=1.20, **tw)
    M['trawertyn_y'] = ML.zellige('M_trawertyn_y', ('Y', 'Z'), (0.56, 0.48, 0.38), (0.60, 0.52, 0.41), szer=0.60, wys=1.20, **tw)
    M['trawertyn_pod'] = ML.zellige('M_trawertyn_pod', ('X', 'Y'), (0.50, 0.42, 0.32), (0.53, 0.45, 0.35), szer=0.60, wys=0.60,
                                    fuga=(0.60, 0.55, 0.46), szum=0.15, rough=0.5, coat=0.0)
    kolory_ksiazek = [(0.45, 0.12, 0.05), (0.62, 0.40, 0.08), (0.10, 0.20, 0.12), (0.05, 0.08, 0.20), (0.75, 0.70, 0.60),
                      (0.02, 0.02, 0.02), (0.55, 0.25, 0.22), (0.25, 0.35, 0.45), (0.60, 0.52, 0.40), (0.32, 0.10, 0.08)]
    M['ksiazki'] = [ML.pbr(f'M_ksiazka_{i}', c, rough=0.7) for i, c in enumerate(kolory_ksiazek)]
    M['plakaty'] = {os.path.basename(p): ML.obraz_mat('M_' + os.path.basename(p), p, rough=0.7)
                    for p in sorted(glob.glob(os.path.join(OBRAZY, 'plakat_*.png')))}


class Mebel:
    def __init__(self, nazwa, kol, loc=(0, 0, 0), rot=(0, 0, 0), skala=(1, 1, 1)):
        self.nazwa, self.kol, self.loc, self.rot, self.skala = nazwa, kol, loc, rot, skala
        self.cz = {}

    def s(self, mat, bevel=0.0, seg=3, gladki=False):
        k = (mat.name, round(bevel, 4), seg, gladki)
        if k not in self.cz:
            self.cz[k] = (L.Siatka(), mat)
        return self.cz[k][0]

    def gotowe(self):
        em = bpy.data.objects.new(self.nazwa, None)
        self.kol.objects.link(em)
        em.location = self.loc
        em.rotation_euler = self.rot
        em.scale = self.skala
        for i, (k, (s, mat)) in enumerate(self.cz.items()):
            ob = ML.obiekt(s, f'{self.nazwa}_{i}', mat, self.kol, bevel=k[1], seg=k[2], gladki=k[3])
            if ob:
                ob.parent = em
        return em


def noga(s, cx, cy, z0, z1, r0=0.022, r1=0.012, n=16):
    ML.obrot(s, cx, cy, [(0, z0), (r1, z0), (r0, z1), (0, z1)], n=n)


def elipsa(s, cx, cy, rx, ry, z0, z1, n=48):
    b = len(s.v)
    s.cyl(0, 0, 1.0, z0, z1, n=n)
    for i in range(b, len(s.v)):
        x, y, z = s.v[i]
        s.v[i] = (cx + x * rx, cy + y * ry, z)


_BIB = {}


def wstaw(asset, kol, loc, rot=0.0, skala=1.0, tylko=None):
    if asset not in _BIB:
        f = glob.glob(os.path.join(ASSETS, asset, '*.blend'))[0]
        with bpy.data.libraries.load(f) as (src, dst):
            dst.objects = list(src.objects)
        _BIB[asset] = [o for o in dst.objects if o is not None and o.type == 'MESH']
    obs = [o for o in _BIB[asset] if tylko is None or o.name.startswith(tylko)]
    mn = Vector((1e9, 1e9, 1e9))
    mx = Vector((-1e9, -1e9, -1e9))
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            mn = Vector(map(min, mn, w))
            mx = Vector(map(max, mx, w))
    c = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
    em = bpy.data.objects.new(f'{asset}_{len(kol.objects)}', None)
    kol.objects.link(em)
    em.location = loc
    em.rotation_euler = (0, 0, rot)
    em.scale = (skala, skala, skala)
    for o in obs:
        n = o.copy()
        n.parent = None
        kol.objects.link(n)
        n.matrix_world = Matrix.Translation(-c) @ o.matrix_world
        n.parent = em
        n.matrix_parent_inverse = Matrix.Identity(4)
        n.matrix_basis = Matrix.Translation(-c) @ o.matrix_world
    return em


def ksiazki(meb, a0, a1, b0, b1, z, os_='x', hmin=0.18, hmax=0.27, przerwa=0.0):
    a = a0
    while a < a1 - 0.02:
        g = RND.uniform(0.018, 0.045)
        h = RND.uniform(hmin, hmax)
        if a + g > a1:
            break
        d = RND.uniform(0.15, b1 - b0)
        s = meb.s(RND.choice(M['ksiazki']), bevel=0.002, seg=1)
        if os_ == 'x':
            s.box(a, a + g, b0, b0 + d, z, z + h)
        else:
            s.box(b0, b0 + d, a, a + g, z, z + h)
        a += g + 0.002
        if przerwa and RND.random() < 0.08:
            a += przerwa


def plakat(kol, nazwa, plik, srodek, normal, w, h, rama=0.025, mat_ramy=None):
    n = Vector(normal).normalized()
    u = Vector((0, 0, 1)).cross(n).normalized() * -1
    v = Vector((0, 0, 1))
    c = Vector(srodek)
    meb = Mebel(nazwa, kol)
    s = meb.s(mat_ramy or M['orzech'], bevel=0.003, seg=1)
    g = 0.03
    p0 = c - u * (w / 2 + rama) - v * (h / 2 + rama)
    x0, x1 = sorted((p0.x, (p0 + u * (w + 2 * rama)).x))
    y0, y1 = sorted((p0.y, (p0 + u * (w + 2 * rama)).y))
    if abs(n.x) > 0.5:
        xa, xb = sorted((c.x, c.x + n.x * g))
        s.box(xa, xb, y0, y0 + rama, p0.z, p0.z + h + 2 * rama)
        s.box(xa, xb, y1 - rama, y1, p0.z, p0.z + h + 2 * rama)
        s.box(xa, xb, y0, y1, p0.z, p0.z + rama)
        s.box(xa, xb, y0, y1, p0.z + h + rama, p0.z + h + 2 * rama)
    else:
        ya, yb = sorted((c.y, c.y + n.y * g))
        s.box(x0, x0 + rama, ya, yb, p0.z, p0.z + h + 2 * rama)
        s.box(x1 - rama, x1, ya, yb, p0.z, p0.z + h + 2 * rama)
        s.box(x0, x1, ya, yb, p0.z, p0.z + rama)
        s.box(x0, x1, ya, yb, p0.z + h + rama, p0.z + h + 2 * rama)
    meb.gotowe()
    ML.plaszczyzna_uv(nazwa + '_obraz', M['plakaty'][plik], kol, c + n * 0.012, u, v, w, h)


def lampa_wiszaca(kol, nazwa, x, y, z_dol, typ, r=0.2, kabel_od=None, moc=40.0):
    meb = Mebel(nazwa, kol)
    zc = z_dol + r
    if typ == 'kula':
        meb.s(M['opal'], gladki=True).kula(x, y, zc, r, n=40, m=20)
    elif typ == 'lampion':
        prof = [(0.0, -r * 0.92)] + [(r * math.sin(math.pi * i / 16) * (1.0 if i % 2 else 0.96), -r * 0.92 * math.cos(math.pi * i / 16))
                                     for i in range(1, 16)] + [(0.0, r * 0.92)]
        ML.obrot(meb.s(M['papier'], gladki=True), x, y, prof, n=48, z0=zc, fale=1, fala_amp=0.015)
        zc = z_dol + r * 0.92
    elif typ == 'grzyb':
        prof = [(0.0, 0.0), (r, 0.0), (r * 0.95, r * 0.35), (r * 0.7, r * 0.6), (r * 0.25, r * 0.72), (0.0, r * 0.74)]
        ML.obrot(meb.s(M['opal'], gladki=True), x, y, prof, n=48, z0=z_dol)
        zc = z_dol + r * 0.3
    zt = zc + (r * 0.74 if typ == 'grzyb' else r)
    s = meb.s(M['czarny'])
    if kabel_od:
        kx, ky = kabel_od
        s.cyl_os((x, y, zt), (x, y, H - 0.25), 0.003, n=6)
        s.cyl_os((x, y, H - 0.25), (x, y, H - 0.01), 0.003, n=6)
        s.cyl_os((x, y, H - 0.01), (kx, ky, H - 0.01), 0.003, n=6)
        meb.s(M['mosiadz']).cyl(x, y, 0.012, H - 0.03, H, n=16)
        meb.s(M['mosiadz']).cyl(kx, ky, 0.05, H - 0.02, H, n=24)
    else:
        s.cyl_os((x, y, zt), (x, y, H), 0.003, n=6)
        meb.s(M['mosiadz']).cyl(x, y, 0.055, H - 0.025, H, n=24)
    meb.s(M['mosiadz']).cyl(x, y, 0.025, zt - 0.01, zt + 0.03, n=16)
    meb.gotowe()
    ML.swiatlo_punkt(nazwa + '_L', kol, (x, y, zc), moc, CIEPLE, r=r * 0.6)


def lampa_stolowa(kol, nazwa, x, y, z, typ='grzyb', moc=12.0, rot=0.0):
    meb = Mebel(nazwa, kol)
    if typ == 'grzyb':
        ML.obrot(meb.s(M['mosiadz'], gladki=True), x, y, [(0, 0), (0.07, 0), (0.07, 0.01), (0.012, 0.02), (0.012, 0.26), (0, 0.26)], n=32, z0=z)
        ML.obrot(meb.s(M['opal'], gladki=True), x, y, [(0.0, 0.0), (0.16, 0.0), (0.15, 0.05), (0.11, 0.10), (0.04, 0.125), (0.0, 0.128)], n=40, z0=z + 0.24)
        zl = z + 0.26
    elif typ == 'kula_mosiadz':
        ML.obrot(meb.s(M['mosiadz'], gladki=True), x, y, [(0, 0), (0.065, 0), (0.065, 0.012), (0.012, 0.03), (0.012, 0.19), (0.03, 0.20), (0, 0.20)], n=32, z0=z)
        meb.s(M['opal'], gladki=True).kula(x, y, z + 0.29, 0.10, n=32, m=16)
        zl = z + 0.29
    elif typ == 'biurkowa':
        c, s_ = math.cos(rot), math.sin(rot)
        w = meb.s(M['szarozielony'], gladki=True)
        w.cyl(x, y, 0.075, z, z + 0.02, n=32)
        top = (x + 0.06 * c, y + 0.06 * s_, z + 0.42)
        w.cyl_os((x, y, z + 0.02), top, 0.009, n=10)
        ML.obrot(w, top[0] + 0.05 * c, top[1] + 0.05 * s_, [(0.0, 0.0), (0.07, -0.10), (0.072, -0.11), (0.0, 0.01)], n=32, z0=top[2])
        meb.s(M['mosiadz'], gladki=True).kula(top[0], top[1], top[2], 0.014, n=12, m=6)
        zl = top[2] - 0.08
        x, y = top[0] + 0.05 * c, top[1] + 0.05 * s_
    else:
        ML.obrot(meb.s(M['ceramika_kremowa'], gladki=True), x, y, [(0, 0), (0.06, 0), (0.09, 0.08), (0.08, 0.16), (0.02, 0.22), (0, 0.22)], n=32, z0=z)
        meb.s(M['opal'], gladki=True).kula(x, y, z + 0.32, 0.10, n=32, m=16)
        zl = z + 0.32
    meb.gotowe()
    ML.swiatlo_punkt(nazwa + '_L', kol, (x, y, zl), moc, CIEPLE, r=0.06)


def lampa_podlogowa_plisowana(kol, nazwa, x, y, moc=25.0):
    meb = Mebel(nazwa, kol)
    d = meb.s(M['dab'], gladki=True)
    for i in range(3):
        a = 2 * math.pi * i / 3
        d.cyl_os((x + 0.20 * math.cos(a), y + 0.20 * math.sin(a), 0.0), (x, y, 0.75), 0.014, n=10)
    d.cyl_os((x, y, 0.70), (x, y, 1.42), 0.013, n=10)
    ML.obrot(meb.s(M['papier']), x, y, [(0.175, 0.0), (0.11, 0.24)], n=60, z0=1.30, fale=1, fala_amp=0.05)
    ML.obrot(meb.s(M['papier']), x, y, [(0.11, 0.24), (0.175, 0.0)], n=60, z0=1.30, fale=1, fala_amp=0.05)
    meb.gotowe()
    ML.swiatlo_punkt(nazwa + '_L', kol, (x, y, 1.42), moc, CIEPLE, r=0.08)


def zaslona(kol, nazwa, x0, x1, y, falda=0.06, z0=0.02, z1=H - 0.03):
    s = L.Siatka()
    n = max(6, int((x1 - x0) / 0.05))
    pts_d, pts_g = [], []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        dy = falda * 0.5 * math.sin(t * n * math.pi)
        pts_d.append((x, y + dy, z0))
        pts_g.append((x, y + dy, z1))
    for i in range(n):
        s.quad([pts_d[i], pts_d[i + 1], pts_g[i + 1], pts_g[i]])
    ob = s.obiekt(nazwa, M['zaslona'], kol, gladki=True)
    md = ob.modifiers.new('Grubosc', 'SOLIDIFY')
    md.thickness = 0.004
    return ob


def zaslona_y(kol, nazwa, y0, y1, x, falda=0.06, z0=0.02, z1=H - 0.03):
    s = L.Siatka()
    n = max(6, int((y1 - y0) / 0.05))
    pd, pg = [], []
    for i in range(n + 1):
        t = i / n
        yy = y0 + (y1 - y0) * t
        dx = falda * 0.5 * math.sin(t * n * math.pi)
        pd.append((x + dx, yy, z0))
        pg.append((x + dx, yy, z1))
    for i in range(n):
        s.quad([pd[i], pd[i + 1], pg[i + 1], pg[i]])
    ob = s.obiekt(nazwa, M['zaslona'], kol, gladki=True)
    md = ob.modifiers.new('Grubosc', 'SOLIDIFY')
    md.thickness = 0.004
    return ob


def wykonczenie():
    kol = L.kolekcja('M_Wykonczenie')
    for ob in bpy.data.collections['V2_Sciany'].objects:
        ob.data.materials.clear()
        ob.data.materials.append(M['sciana'])
    for ob in bpy.data.collections['V2_Podlogi'].objects:
        ob.data.materials.clear()
        ob.data.materials.append(M['terrazzo'] if ob.name == 'Podloga_lazienka' else M['jodelka'])
    for ob in bpy.data.collections['V2_Sufit'].objects:
        ob.data.materials.clear()
        ob.data.materials.append(M['sufit'])
    g = bpy.data.materials.get('V2_grzejnik')
    if g:
        g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.85, 0.85, 0.84, 1)
    rama = bpy.data.materials.get('V2_rama')
    if rama:
        rama.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.10, 0.10, 0.11, 1)
        rama.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.4
    sz = bpy.data.materials.get('V2_szklo')
    if sz:
        b = sz.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (0.9, 0.95, 0.95, 1)
        b.inputs['Alpha'].default_value = 0.08
        b.inputs['Roughness'].default_value = 0.0
    dw = bpy.data.materials.get('V2_drzwi_rzut')
    if dw:
        dw.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.05, 0.05, 0.055, 1)
    ML.box('Akcent_sypialnia', M['szalwia'], kol, 0.0, 0.004, W.Y['syp0'], W.Y['pln'], 0.0, H)
    ext = L.kolekcja('M_Otoczenie')
    ML.box('Balkon_plyta', M['beton'], ext, -0.25, 8.09, W.Y['pln'] + 0.25, W.Y['pln'] + 1.75, -0.22, -0.02)
    s = L.Siatka()
    s.box(-0.25, 8.09, W.Y['pln'] + 1.70, W.Y['pln'] + 1.75, -0.02, 1.10)
    ML.obiekt(s, 'Balkon_balustrada', M['szklo_cien'], ext)
    ML.box('Balkon_porecz', M['grafit'], ext, -0.25, 8.09, W.Y['pln'] + 1.69, W.Y['pln'] + 1.76, 1.08, 1.12)
    ML.box('Teren', M['trawa'], ext, -40, 48, 9.5, 60, -9.0, -8.9)
    for nazwa, d in W.DRZWI.items():
        if 'balkon' in nazwa or nazwa == 'Drzwi_wejsciowe':
            continue
        meb = Mebel('Skrzydlo_' + nazwa, kol)
        sk = d['skrzydlo']
        if d['os'] == 'y':
            wall0 = d['sciana'] if d['do_wnetrza'] < 0 else d['sciana'] + 0.10
            x_in = d['sciana'] if d['do_wnetrza'] < 0 else d['sciana'] + 0.10
            xa, xb = sorted((x_in, x_in + d['do_wnetrza'] * sk))
            yz = d['zawias']
            ya, yb = (yz - 0.04, yz) if yz > d['od'] + 0.1 else (yz, yz + 0.04)
            meb.s(M['biel_drzwi'], bevel=0.003, seg=1).box(xa, xb, ya, yb, 0.01, 2.03)
            hx = xa + 0.06 if d['do_wnetrza'] < 0 else xb - 0.06
            for yy in (ya - 0.05, yb + 0.05):
                meb.s(M['mosiadz']).box(hx - 0.06 if d['do_wnetrza'] < 0 else hx, hx if d['do_wnetrza'] < 0 else hx + 0.06,
                                        min(yy, yy + 0.01), max(yy, yy + 0.01), 1.02, 1.04)
            fr = meb.s(M['biel_drzwi'], bevel=0.002, seg=1)
            t0, t1 = d['sciana'], d['sciana'] + 0.10
            fr.box(t0 - 0.01, t1 + 0.01, d['od'], d['od'] + 0.03, 0, 2.06)
            fr.box(t0 - 0.01, t1 + 0.01, d['do'] - 0.03, d['do'], 0, 2.06)
            fr.box(t0 - 0.01, t1 + 0.01, d['od'], d['do'], 2.03, 2.06)
        else:
            y_in = d['sciana']
            ya, yb = sorted((y_in, y_in + d['do_wnetrza'] * sk))
            xz = d['zawias']
            xa, xb = (xz - 0.04, xz) if xz > d['od'] + 0.1 else (xz, xz + 0.04)
            meb.s(M['biel_drzwi'], bevel=0.003, seg=1).box(xa, xb, ya, yb, 0.01, 2.03)
            fr = meb.s(M['biel_drzwi'], bevel=0.002, seg=1)
            t0, t1 = W.Y['hol1'], W.Y['syp0']
            fr.box(d['od'], d['od'] + 0.03, t0 - 0.01, t1 + 0.01, 0, 2.06)
            fr.box(d['do'] - 0.03, d['do'], t0 - 0.01, t1 + 0.01, 0, 2.06)
            fr.box(d['od'], d['do'], t0 - 0.01, t1 + 0.01, 2.03, 2.06)
        meb.gotowe()
    ML.box('Klamka_wejscie', M['mosiadz'], kol, 4.12, 4.26, -0.05, -0.03, 1.02, 1.04)


def kuchnia():
    kol = L.kolekcja('M_Kuchnia')
    meb = Mebel('Kuchnia', kol)
    fr = meb.s(M['orzech'], bevel=0.0015, seg=1)
    kor = meb.s(M['grafit'])
    blat = meb.s(M['marmur'], bevel=0.003, seg=2)
    uch = meb.s(M['mosiadz'], bevel=0.002, seg=1)
    Z_COK, Z_BLAT, GR_BLAT = 0.08, 0.88, 0.04
    Z_GORA0, Z_GORA1 = 1.45, 2.466
    G = 0.003
    yf = 0.62

    def front_pd(x0, x1, z0, z1, uchwyt='poziomy'):
        fr.box(x0 + G, x1 - G, yf - 0.019, yf, z0 + G, z1 - G)
        if uchwyt == 'poziomy':
            c = (x0 + x1) / 2
            uch.box(c - 0.10, c + 0.10, yf, yf + 0.018, z1 - 0.05, z1 - 0.038)
        elif uchwyt == 'pion_dol':
            uch.box(x1 - 0.045, x1 - 0.033, yf, yf + 0.018, z1 - 0.20, z1 - 0.04)
        elif uchwyt == 'pion_gora':
            uch.box(x1 - 0.045, x1 - 0.033, yf, yf + 0.018, z0 + 0.04, z0 + 0.20)

    kor.box(5.12, 7.04, 0.0, 0.55, 0.0, Z_COK)
    fr.box(5.12, 5.24, 0.0, yf, 0.0, H)
    kor.box(5.24, 5.84, 0.0, yf - 0.019, Z_COK, H)
    front_pd(5.24, 5.84, Z_COK, Z_BLAT, 'pion_gora')
    front_pd(5.24, 5.84, Z_BLAT, 1.87, 'pion_dol')
    front_pd(5.24, 5.84, 1.87, 2.466, 'brak')
    fr.box(5.24, 5.84, yf - 0.019, yf, 2.466, H)
    kor.box(5.84, 7.04, 0.0, yf - 0.019, Z_COK, Z_BLAT)
    front_pd(5.84, 6.44, Z_COK, Z_BLAT, 'poziomy')
    front_pd(6.44, 7.04, Z_COK, Z_BLAT, 'poziomy')
    xs0, xs1, ys0, ys1 = 6.54, 6.94, 0.09, 0.51
    blat.box(5.84, 7.04, 0.0, 0.635, Z_BLAT, Z_BLAT + GR_BLAT)
    zl = meb.s(M['stal'], bevel=0.004, seg=2)
    zl.box(xs0, xs1, ys0, ys1, Z_BLAT + GR_BLAT, Z_BLAT + GR_BLAT + 0.002)
    meb.s(M['czarny']).box(xs0 + 0.03, xs1 - 0.03, ys0 + 0.03, ys1 - 0.03, Z_BLAT + GR_BLAT + 0.002, Z_BLAT + GR_BLAT + 0.003)
    b = meb.s(M['mosiadz'], gladki=True)
    b.cyl(6.74, 0.05, 0.025, Z_BLAT + GR_BLAT, Z_BLAT + GR_BLAT + 0.05, n=20)
    b.cyl_os((6.74, 0.05, Z_BLAT + GR_BLAT), (6.74, 0.05, Z_BLAT + 0.38), 0.013, n=16)
    b.cyl_os((6.74, 0.05, Z_BLAT + 0.38), (6.74, 0.22, Z_BLAT + 0.38), 0.013, n=16)
    b.cyl_os((6.74, 0.22, Z_BLAT + 0.38), (6.74, 0.22, Z_BLAT + 0.30), 0.012, n=16)
    b.box(6.775, 6.79, 0.04, 0.06, Z_BLAT + 0.12, Z_BLAT + 0.20)
    kor.box(5.84, 6.44, 0.0, 0.35, Z_GORA0, H)
    fr.box(5.84 + G, 6.44 - G, 0.35, 0.369, Z_GORA0 + G, Z_GORA1 - G)
    uch.box(6.44 - 0.045, 6.44 - 0.033, 0.369, 0.387, Z_GORA0 + 0.04, Z_GORA0 + 0.20)
    fr.box(5.84, 6.44, 0.35, 0.369, Z_GORA1, H)
    for zp in (1.55, 1.95):
        meb.s(M['orzech'], bevel=0.003, seg=1).box(6.46, 7.03, 0.0, 0.26, zp, zp + 0.03)
        uch.box(6.50, 6.52, 0.0, 0.26, zp - 0.10, zp)
        uch.box(6.97, 6.99, 0.0, 0.26, zp - 0.10, zp)
    xw0, xw1 = 7.205, 7.84
    xf = xw0 + 0.015

    def front_wsch(y0, y1, z0, z1, uchwyt='poziomy'):
        fr.box(xf - 0.019, xf, y0 + G, y1 - G, z0 + G, z1 - G)
        c = (y0 + y1) / 2
        if uchwyt == 'poziomy':
            uch.box(xf - 0.018, xf, c - 0.10, c + 0.10, z1 - 0.05, z1 - 0.038)
        elif uchwyt == 'pion_dol':
            uch.box(xf - 0.018, xf, y0 + 0.033, y0 + 0.045, z1 - 0.20, z1 - 0.04)
        elif uchwyt == 'pion_gora':
            uch.box(xf - 0.018, xf, y0 + 0.033, y0 + 0.045, z0 + 0.04, z0 + 0.20)

    ya, yb = W.Y['szacht1'], 2.55
    kor.box(xw0 + 0.05, xw1, ya, yb, 0.0, Z_COK)
    kor.box(xf, xw1, ya, yb, Z_COK, Z_BLAT)
    front_wsch(0.65, 0.95, Z_COK, Z_BLAT, 'pion_dol')
    front_wsch(0.95, 1.55, Z_COK, 0.22, 'poziomy')
    meb.s(M['czarne_szklo'], bevel=0.002, seg=1).box(xf - 0.02, xf, 0.955, 1.545, 0.225, 0.82)
    meb.s(M['stal'], gladki=True).cyl_os((xf - 0.04, 1.00, 0.78), (xf - 0.04, 1.50, 0.78), 0.008, n=12)
    for z0, z1 in ((Z_COK, 0.36), (0.36, 0.62), (0.62, Z_BLAT)):
        front_wsch(1.55, 2.15, z0, z1, 'poziomy')
    front_wsch(2.15, 2.55, Z_COK, Z_BLAT, 'pion_dol')
    blat.box(xw0, xw1, ya, yb, Z_BLAT, Z_BLAT + GR_BLAT)
    meb.s(M['czarne_szklo'], bevel=0.003, seg=1).box(7.25, 7.77, 0.96, 1.54, Z_BLAT + GR_BLAT, Z_BLAT + GR_BLAT + 0.005)
    kor.box(7.47, xw1, ya, yb, Z_GORA0, H)
    for y0, y1 in ((0.65, 0.95), (0.95, 1.55), (1.55, 2.15), (2.15, 2.55)):
        z0 = Z_GORA0 + (0.05 if (y0, y1) == (0.95, 1.55) else 0.0)
        fr.box(7.451, 7.47, y0 + G, y1 - G, z0 + G, Z_GORA1 - G)
        uch.box(7.433, 7.451, y0 + 0.033, y0 + 0.045, z0 + 0.04, z0 + 0.20)
    fr.box(7.451, 7.47, ya, yb, Z_GORA1, H)
    meb.s(M['stal'], bevel=0.002, seg=1).box(7.30, 7.47, 0.96, 1.54, Z_GORA0 - 0.002, Z_GORA0 + 0.05)
    meb.s(M['orzech'], bevel=0.0015, seg=1).box(7.205, xw1, 2.55, 2.57, 0.0, Z_BLAT + GR_BLAT)
    meb.s(M['orzech'], bevel=0.0015, seg=1).box(7.45, xw1, 2.55, 2.57, Z_GORA0, H)
    meb.s(M['led']).box(5.86, 6.42, 0.30, 0.33, Z_GORA0 - 0.006, Z_GORA0 - 0.002)
    meb.s(M['led']).box(7.50, 7.53, 0.67, 2.53, Z_GORA0 - 0.006, Z_GORA0 - 0.002)
    tz = meb.s(M['zellige_x'])
    tz.box(5.84, 7.04, 0.0, 0.008, Z_BLAT + GR_BLAT, Z_GORA0)
    tz.box(6.44, 7.04, 0.0, 0.008, Z_GORA0, H)
    meb.s(M['zellige_y']).box(7.032, 7.04, 0.0, 0.635, Z_BLAT + GR_BLAT, H)
    meb.s(M['zellige_y']).box(xw1 - 0.008, xw1, ya, yb, Z_BLAT + GR_BLAT, Z_GORA0)
    meb.s(M['agd'], bevel=0.003, seg=1).box(7.025, 7.032, 0.20, 0.40, 2.25, 2.45)
    meb.gotowe()
    ML.swiatlo_punkt('LED_pd', kol, (6.14, 0.31, Z_GORA0 - 0.01), 25, CIEPLE, typ='AREA', rozmiar=(0.56, 0.03))
    ML.swiatlo_punkt('LED_wsch', kol, (7.515, 1.60, Z_GORA0 - 0.01), 60, CIEPLE, typ='AREA', rozmiar=(0.03, 1.86))
    d = Mebel('Kuchnia_dodatki', kol)
    ML.obrot(d.s(M['czarny'], gladki=True), 7.55, 2.30, [(0, 0), (0.09, 0), (0.09, 0.30), (0.0, 0.30)], n=6, z0=Z_BLAT + GR_BLAT)
    d.s(M['orzech'], bevel=0.004, seg=2).box(7.62, 7.83, 1.62, 1.98, Z_BLAT + GR_BLAT, Z_BLAT + GR_BLAT + 0.02)
    ML.obrot(d.s(M['ceramika_kremowa'], gladki=True), 7.62, 0.80, [(0, 0), (0.07, 0), (0.08, 0.10), (0.06, 0.16), (0, 0.16)], n=24, z0=Z_BLAT + GR_BLAT)
    ML.obrot(d.s(M['stal'], gladki=True), 7.66, 1.25, [(0, 0), (0.10, 0), (0.10, 0.12), (0, 0.12)], n=24, z0=Z_BLAT + GR_BLAT + 0.005)
    for i, (x, h) in enumerate(((6.55, 0.10), (6.63, 0.14), (6.71, 0.12))):
        ML.obrot(d.s(M['szklo'], gladki=True), x, 0.12, [(0, 0), (0.035, 0), (0.035, h), (0, h)], n=20, z0=1.58)
    for i in range(5):
        ML.obrot(d.s(M['ceramika'], gladki=True), 6.80 + i * 0.008, 0.13, [(0, 0), (0.11, 0.0), (0.12, 0.015), (0, 0.015)], n=32, z0=1.58 + i * 0.016)
    d.gotowe()
    wstaw('potted_plant_04', kol, (6.95, 0.12, 1.98), 0.4, 0.9)
    wstaw('wooden_bowl_01', kol, (6.10, 0.35, Z_BLAT + GR_BLAT), 0.0, 1.0)
    wstaw('ceramic_vase_04', kol, (6.62, 0.12, 1.98), 0.0, 0.6)
    lampa_wiszaca(kol, 'Lampa_kuchnia', 6.20, 1.60, 2.02, 'kula', r=0.14, moc=30)


def jadalnia():
    kol = L.kolekcja('M_Jadalnia')
    x0, x1, y0, y1 = 6.62, 7.82, 2.95, 3.65
    meb = Mebel('Stol', kol)
    meb.s(M['orzech'], bevel=0.004, seg=2).box(x0, x1, y0, y1, 0.72, 0.75)
    meb.s(M['orzech'], bevel=0.002, seg=1).box(x0 + 0.06, x1 - 0.06, y0 + 0.06, y1 - 0.06, 0.64, 0.72)
    for x in (x0 + 0.07, x1 - 0.07):
        for y in (y0 + 0.07, y1 - 0.07):
            noga(meb.s(M['orzech'], gladki=True), x, y, 0.0, 0.72, r0=0.028, r1=0.018)
    meb.gotowe()

    def krzeslo(nazwa, cx, cy, rot):
        k = Mebel(nazwa, kol, loc=(cx, cy, 0), rot=(0, 0, rot))
        w = k.s(M['orzech'], gladki=True)
        for x in (-0.19, 0.19):
            noga(w, x, -0.19, 0.0, 0.45, r0=0.016, r1=0.012)
            w.cyl_os((x, 0.20, 0.0), (x, 0.23, 0.84), 0.014, n=12)
        k.s(M['orzech'], bevel=0.004, seg=1).box(-0.225, 0.225, -0.225, 0.205, 0.43, 0.46)
        k.s(M['rattan'], bevel=0.01, seg=2).box(-0.205, 0.205, -0.205, 0.19, 0.455, 0.47)
        k.s(M['orzech'], bevel=0.006, seg=2).box(-0.22, 0.22, 0.20, 0.235, 0.62, 0.84)
        k.s(M['rattan']).box(-0.18, 0.18, 0.195, 0.20, 0.65, 0.81)
        k.gotowe()

    krzeslo('Krzeslo_1', 6.95, 2.72, math.pi)
    krzeslo('Krzeslo_2', 7.50, 2.72, math.pi)
    krzeslo('Krzeslo_3', 6.95, 3.88, 0.0)
    krzeslo('Krzeslo_4', 7.50, 3.88, 0.0)
    wstaw('ceramic_vase_01', kol, (7.30, 3.30, 0.75), 0.3, 0.75)
    d = Mebel('Stol_dodatki', kol)
    ML.obrot(d.s(M['ceramika_kremowa'], gladki=True), 7.05, 3.25, [(0, 0), (0.14, 0), (0.16, 0.04), (0.17, 0.06), (0, 0.02)], n=40, z0=0.75)
    for i in range(3):
        d.s(M['czerwony'] if 'czerwony' in M else M['terakota'], gladki=True).kula(7.02 + i * 0.05, 3.24 + (i % 2) * 0.04, 0.81, 0.035, n=16, m=8)
    d.s(M['len_oliwka'], bevel=0.003, seg=1).box(7.15, 7.45, 2.97, 3.63, 0.75, 0.753)
    d.gotowe()
    lampa_wiszaca(kol, 'Lampa_jadalnia', 7.22, 3.30, 1.45, 'lampion', r=0.27, kabel_od=W.SUFIT['jadalnia'], moc=60)
    plakat(kol, 'Plakat_jadalnia', 'plakat_slonce.png', (W.X['wsch'], 3.30, 1.55), (-1, 0, 0), 0.60, 0.80)


def salon():
    kol = L.kolekcja('M_Salon')
    xf, xb, y0, y1 = 6.75, 7.67, 4.15, 6.25
    meb = Mebel('Kanapa', kol)
    nogi = meb.s(M['orzech'], gladki=True)
    for x in (xf + 0.07, xb - 0.07):
        for y in (y0 + 0.07, y1 - 0.07):
            noga(nogi, x, y, 0.0, 0.17, r0=0.024, r1=0.015)
    meb.s(M['orzech'], bevel=0.006, seg=2).box(xf + 0.02, xb - 0.02, y0 + 0.02, y1 - 0.02, 0.15, 0.19)
    tap = meb.s(M['boucle'], bevel=0.035, seg=4)
    tap.box(xf + 0.03, xb - 0.03, y0 + 0.03, y1 - 0.03, 0.19, 0.40)
    tap.box(xf + 0.02, xb, y0, y0 + 0.17, 0.19, 0.62)
    tap.box(xf + 0.02, xb, y1 - 0.17, y1, 0.19, 0.62)
    tap.box(xb - 0.20, xb, y0 + 0.15, y1 - 0.15, 0.36, 0.74)
    pod = meb.s(M['boucle'], bevel=0.05, seg=5)
    ym = (y0 + y1) / 2
    pod.box(xf, xb - 0.19, y0 + 0.17, ym - 0.004, 0.38, 0.52)
    pod.box(xf, xb - 0.19, ym + 0.004, y1 - 0.17, 0.38, 0.52)
    opar = meb.s(M['boucle'], bevel=0.07, seg=5)
    opar.box(xb - 0.40, xb - 0.17, y0 + 0.17, ym - 0.004, 0.50, 0.88)
    opar.box(xb - 0.40, xb - 0.17, ym + 0.004, y1 - 0.17, 0.50, 0.88)
    meb.gotowe()
    for i, (y, mat, rot) in enumerate(((y0 + 0.36, M['len_rdza'], 0.10), (y0 + 0.62, M['welur_musztarda'], -0.08),
                                       (y1 - 0.40, M['len_oliwka'], 0.12))):
        p = Mebel(f'Poduszka_{i}', kol, loc=(xb - 0.44, y, 0.70), rot=(0, -0.35, rot))
        p.s(mat, bevel=0.06, seg=5).box(-0.06, 0.06, -0.22, 0.22, -0.20, 0.20)
        p.gotowe()
    k = Mebel('Koc', kol)
    k.s(M['len_owies'], bevel=0.01, seg=2).box(xf - 0.01, xb + 0.0, y1 - 0.17, y1 - 0.02, 0.62, 0.64)
    k.s(M['len_owies'], bevel=0.01, seg=2).box(xf - 0.03, xf - 0.01, y1 - 0.17, y1 - 0.02, 0.25, 0.64)
    k.gotowe()
    tv_y0, tv_y1 = 4.42, 6.02
    lam = Mebel('Lamele', kol)
    lam.s(M['filc']).box(W.X['sal0'], W.X['sal0'] + 0.01, tv_y0, tv_y1, 0.0, H)
    y = tv_y0 + 0.008
    sl = lam.s(M['orzech'])
    while y + 0.03 <= tv_y1:
        sl.box(W.X['sal0'] + 0.01, W.X['sal0'] + 0.03, y, y + 0.03, 0.0, H)
        y += 0.045
    lam.gotowe()
    rtv = Mebel('Szafka_RTV', kol)
    xa, xb2 = W.X['sal0'] + 0.04, W.X['sal0'] + 0.44
    rtv.s(M['orzech'], bevel=0.004, seg=2).box(xa, xb2, tv_y0, tv_y1, 0.16, 0.58)
    for i in range(4):
        ya = tv_y0 + i * (tv_y1 - tv_y0) / 4
        yb = ya + (tv_y1 - tv_y0) / 4
        rtv.s(M['orzech_j'], bevel=0.002, seg=1).box(xb2, xb2 + 0.012, ya + 0.004, yb - 0.004, 0.19, 0.55)
        rtv.s(M['mosiadz'], gladki=True).cyl_os((xb2 + 0.012, (ya + yb) / 2, 0.50), (xb2 + 0.03, (ya + yb) / 2, 0.50), 0.01, n=12)
    for yy in (tv_y0 + 0.08, tv_y1 - 0.08):
        for xx in (xa + 0.06, xb2 - 0.06):
            noga(rtv.s(M['mosiadz'], gladki=True), xx, yy, 0.0, 0.16, r0=0.014, r1=0.009)
    rtv.gotowe()
    tvc = (tv_y0 + tv_y1) / 2
    tv = Mebel('TV_55', kol)
    tw, th = 1.232, 0.712
    tv.s(M['czarny'], bevel=0.003, seg=1).box(W.X['sal0'] + 0.035, W.X['sal0'] + 0.06, tvc - tw / 2, tvc + tw / 2, 1.12 - th / 2, 1.12 + th / 2)
    tv.s(M['ekran']).box(W.X['sal0'] + 0.06, W.X['sal0'] + 0.0615, tvc - tw / 2 + 0.006, tvc + tw / 2 - 0.006, 1.12 - th / 2 + 0.006, 1.12 + th / 2 - 0.006)
    tv.gotowe()
    lampa_stolowa(kol, 'Lampka_RTV', W.X['sal0'] + 0.24, tv_y1 - 0.18, 0.58, 'kula', moc=10)
    wstaw('brass_candleholders', kol, (W.X['sal0'] + 0.22, tv_y0 + 0.22, 0.58), 0.0, 0.45)
    wstaw('decorative_book_set_01', kol, (W.X['sal0'] + 0.24, tv_y0 + 0.62, 0.58), 0.0, 0.85)
    wstaw('ceramic_vase_02', kol, (W.X['sal0'] + 0.24, tvc + 0.30, 0.58), 0.0, 0.7)
    st = Mebel('Stolik_kawowy', kol)
    cx, cy = 6.23, 5.20
    elipsa(st.s(M['orzech'], gladki=False), cx, cy, 0.23, 0.45, 0.39, 0.42, n=64)
    elipsa(st.s(M['orzech']), cx, cy, 0.20, 0.42, 0.33, 0.39, n=64)
    for yy in (cy - 0.30, cy + 0.30):
        noga(st.s(M['orzech'], gladki=True), cx, yy, 0.0, 0.33, r0=0.03, r1=0.02)
    st.gotowe()
    wstaw('wooden_bowl_01', kol, (cx, cy - 0.18, 0.42), 0.0, 0.8)
    wstaw('decorative_book_set_01', kol, (cx + 0.02, cy + 0.20, 0.42), math.pi / 2, 0.7)
    d = Mebel('Dywan_salon', kol)
    d.s(M['dywan_pasy'], bevel=0.004, seg=1).box(5.62, 7.22, 4.05, 6.35, 0.0, 0.012)
    d.gotowe()
    f = Mebel('Fotel', kol, loc=(5.78, 6.55, 0), rot=(0, 0, math.radians(-140)))
    for x in (-0.28, 0.28):
        for y in (-0.28, 0.28):
            noga(f.s(M['orzech'], gladki=True), x, y, 0.0, 0.16, r0=0.022, r1=0.014)
    fw = f.s(M['welur_zielony'], bevel=0.07, seg=5)
    fw.box(-0.36, 0.36, -0.36, 0.38, 0.16, 0.44)
    fw.box(-0.36, 0.36, 0.18, 0.38, 0.40, 0.86)
    fw.box(-0.36, -0.24, -0.30, 0.38, 0.40, 0.64)
    fw.box(0.24, 0.36, -0.30, 0.38, 0.40, 0.64)
    f.s(M['welur_zielony'], bevel=0.06, seg=5).box(-0.25, 0.25, -0.34, 0.20, 0.42, 0.53)
    f.gotowe()
    lampa_podlogowa_plisowana(kol, 'Lampa_podlogowa', 5.48, 6.84, moc=30)
    wstaw('pachira_aquatica_01', kol, (7.70, 6.78, 0.0), 0.8, 0.95)
    wstaw('calathea_orbifolia_01', kol, (5.62, 6.12, 0.0), 0.0, 1.0, tylko='calathea_orbifolia_01_a')
    ac = Mebel('Klimatyzator', kol)
    ac.s(M['agd'], bevel=0.02, seg=4).box(W.X['wsch'] - 0.21, W.X['wsch'], 6.15, 6.95, 2.20, 2.50)
    ac.s(M['grafit']).box(W.X['wsch'] - 0.215, W.X['wsch'] - 0.17, 6.19, 6.91, 2.215, 2.235)
    ac.gotowe()
    zaslona(kol, 'Zaslona_salon_L', 5.70, 6.10, W.Y['pln'] - 0.07)
    zaslona(kol, 'Zaslona_salon_P', 7.58, 7.80, W.Y['pln'] - 0.07)
    ML.box('Szyna_salon', M['grafit'], kol, 5.65, 7.82, W.Y['pln'] - 0.10, W.Y['pln'] - 0.04, H - 0.03, H)
    for i, (y, plik, w, h, z) in enumerate(((4.60, 'plakat_matisse_zielony.png', 0.50, 0.70, 1.55),
                                            (5.20, 'plakat_bauhaus.png', 0.50, 0.70, 1.62),
                                            (5.80, 'plakat_matisse_terakota.png', 0.50, 0.70, 1.55))):
        plakat(kol, f'Plakat_salon_{i}', plik, (W.X['wsch'], y, z), (-1, 0, 0), w, h)
    pol = Mebel('Polka_salon', kol)
    pol.s(M['orzech'], bevel=0.003, seg=1).box(W.X['sal0'], W.X['sal0'] + 0.24, 6.20, 7.00, 1.70, 1.73)
    pol.s(M['mosiadz']).box(W.X['sal0'], W.X['sal0'] + 0.20, 6.30, 6.31, 1.62, 1.70)
    pol.s(M['mosiadz']).box(W.X['sal0'], W.X['sal0'] + 0.20, 6.89, 6.90, 1.62, 1.70)
    ksiazki(pol, 6.25, 6.62, W.X['sal0'] + 0.01, W.X['sal0'] + 0.22, 1.73, os_='y')
    pol.gotowe()
    wstaw('ceramic_vase_03', kol, (W.X['sal0'] + 0.12, 6.75, 1.73), 0.0, 0.55)
    wstaw('potted_plant_04', kol, (W.X['sal0'] + 0.12, 6.90, 1.73), 0.0, 0.8)
    lampa_wiszaca(kol, 'Lampa_salon', W.SUFIT['salon'][0], W.SUFIT['salon'][1], 1.80, 'lampion', r=0.30, moc=50)


def przedpokoj():
    kol = L.kolekcja('M_Przedpokoj')
    meb = Mebel('Szafa_przedpokoj', kol)
    kor = meb.s(M['biel_drzwi'])
    fr = meb.s(M['orzech'], bevel=0.0015, seg=1)
    x0, x1 = W.X['szacht_hol1'], 3.34
    kor.box(x0, x1, 0.0, 0.58, 0.0, H)
    fr.box(x0 + 0.003, (x0 + x1) / 2 - 0.0015, 0.58, 0.60, 0.01, 2.36)
    fr.box((x0 + x1) / 2 + 0.0015, x1 - 0.003, 0.58, 0.60, 0.01, 2.36)
    fr.box(x0, x1, 0.58, 0.60, 2.363, H)
    kor.box(3.34, 3.86, 0.0, 0.28, 0.0, H)
    fr.box(3.343, 3.857, 0.28, 0.30, 0.01, 2.36)
    fr.box(3.34, 3.86, 0.28, 0.30, 2.363, H)
    u = meb.s(M['mosiadz'], gladki=True)
    for x, y in (((x0 + x1) / 2 - 0.04, 0.60), ((x0 + x1) / 2 + 0.04, 0.60), (3.80, 0.30)):
        u.cyl_os((x, y, 1.05), (x, y + 0.025, 1.05), 0.012, n=12)
    meb.gotowe()
    l = Mebel('Laweczka', kol)
    l.s(M['orzech'], bevel=0.004, seg=2).box(3.95, 5.05, 2.07, 2.40, 0.40, 0.44)
    l.s(M['orzech'], bevel=0.003, seg=1).box(3.98, 5.02, 2.10, 2.37, 0.10, 0.12)
    for x in (3.99, 5.01):
        for y in (2.11, 2.36):
            l.s(M['czarny']).box(x - 0.01, x + 0.01, y - 0.01, y + 0.01, 0.0, 0.40)
    l.s(M['len_owies'], bevel=0.02, seg=3).box(4.30, 5.03, 2.09, 2.39, 0.44, 0.50)
    for i, x in enumerate((4.05, 4.25, 4.62, 4.84)):
        l.s(RND.choice(M['ksiazki']), bevel=0.01, seg=2).box(x, x + 0.11, 2.14, 2.38, 0.12, 0.22)
    l.gotowe()
    h = Mebel('Wieszak', kol)
    h.s(M['orzech'], bevel=0.003, seg=1).box(4.55, 5.15, W.Y['hol2'] - 0.02, W.Y['hol2'], 1.68, 1.76)
    for x in (4.65, 4.80, 4.95, 5.08):
        h.s(M['mosiadz'], gladki=True).kula(x, W.Y['hol2'] - 0.06, 1.72, 0.018, n=12, m=6)
        h.s(M['mosiadz']).cyl_os((x, W.Y['hol2'] - 0.02, 1.72), (x, W.Y['hol2'] - 0.05, 1.72), 0.006, n=8)
    h.s(M['len_rdza'], bevel=0.02, seg=3).box(4.75, 4.85, W.Y['hol2'] - 0.12, W.Y['hol2'] - 0.03, 1.10, 1.70)
    h.gotowe()
    lu = Mebel('Lustro_przedpokoj', kol)
    ML.obrot(lu.s(M['mosiadz'], gladki=True), 0, 0, [(0.0, 0.0), (0.33, 0.0), (0.33, 0.02), (0.0, 0.02)], n=64)
    ML.obrot(lu.s(M['lustro'], gladki=True), 0, 0, [(0.0, 0.020), (0.31, 0.020), (0.31, 0.022), (0.0, 0.022)], n=64)
    lu.loc = (W.X['hol0'] + 0.10, 2.60, 1.50)
    lu.rot = (0, math.pi / 2, 0)
    lu.gotowe()
    dy = Mebel('Dywan_wejscie', kol)
    dy.s(M['juta'], bevel=0.005, seg=1).box(4.10, 5.05, 0.25, 0.85, 0.0, 0.01)
    dy.gotowe()
    wstaw('potted_plant_02', kol, (3.82, 2.18, 0.0), 0.0, 1.0)
    lampa_wiszaca(kol, 'Lampa_przedpokoj', W.SUFIT['przedpokoj'][0], W.SUFIT['przedpokoj'][1], H - 0.34, 'kula', r=0.15, moc=30)
    plakat(kol, 'Plakat_przedpokoj', 'plakat_twarz.png', (W.X['hol0'] + 0.10, 0.90, 1.55), (1, 0, 0), 0.30, 0.40)


def sypialnia():
    kol = L.kolekcja('M_Sypialnia')
    x0, x1, y0, y1 = 0.02, 2.17, 4.50, 6.22
    meb = Mebel('Lozko', kol)
    meb.s(M['orzech'], bevel=0.006, seg=2).box(x0, x0 + 0.06, y0, y1, 0.10, 1.05)
    meb.s(M['len_owies'], bevel=0.04, seg=4).box(x0 + 0.06, x0 + 0.14, y0 + 0.08, y1 - 0.08, 0.50, 1.00)
    meb.s(M['orzech'], bevel=0.005, seg=2).box(x0 + 0.06, x1, y0, y1, 0.16, 0.34)
    for x in (x0 + 0.10, x1 - 0.08):
        for y in (y0 + 0.08, y1 - 0.08):
            noga(meb.s(M['orzech'], gladki=True), x, y, 0.0, 0.16, r0=0.03, r1=0.02)
    meb.s(M['materac'], bevel=0.04, seg=3).box(x0 + 0.08, x1 - 0.06, y0 + 0.05, y1 - 0.05, 0.30, 0.54)
    meb.s(M['len_bialy'], bevel=0.05, seg=4).box(x0 + 0.65, x1 - 0.04, y0 + 0.03, y1 - 0.03, 0.50, 0.60)
    meb.s(M['len_oliwka'], bevel=0.03, seg=3).box(x1 - 0.55, x1 - 0.02, y0 + 0.01, y1 - 0.01, 0.58, 0.625)
    pod = meb.s(M['len_bialy'], bevel=0.07, seg=5)
    pod.box(x0 + 0.16, x0 + 0.34, y0 + 0.12, y0 + 0.82, 0.54, 0.78)
    pod.box(x0 + 0.16, x0 + 0.34, y1 - 0.82, y1 - 0.12, 0.54, 0.78)
    meb.s(M['len_rdza'], bevel=0.06, seg=5).box(x0 + 0.34, x0 + 0.46, y0 + 0.55, y0 + 0.95, 0.56, 0.80)
    meb.s(M['welur_musztarda'], bevel=0.05, seg=5).box(x0 + 0.35, x0 + 0.46, y1 - 0.95, y1 - 0.62, 0.56, 0.76)
    meb.gotowe()
    for i, (ya, yb) in enumerate(((4.03, 4.47), (6.25, 6.69))):
        sn = Mebel(f'Szafka_nocna_{i}', kol)
        sn.s(M['orzech'], bevel=0.004, seg=2).box(0.02, 0.44, ya, yb, 0.16, 0.52)
        sn.s(M['orzech_j'], bevel=0.002, seg=1).box(0.44, 0.452, ya + 0.01, yb - 0.01, 0.36, 0.50)
        sn.s(M['mosiadz'], gladki=True).cyl_os((0.452, (ya + yb) / 2, 0.43), (0.47, (ya + yb) / 2, 0.43), 0.009, n=12)
        for x in (0.06, 0.40):
            for y in (ya + 0.04, yb - 0.04):
                noga(sn.s(M['orzech'], gladki=True), x, y, 0.0, 0.16, r0=0.016, r1=0.01)
        sn.gotowe()
        lampa_stolowa(kol, f'Lampka_nocna_{i}', 0.20, (ya + yb) / 2, 0.52, 'grzyb', moc=8)
    wstaw('decorative_book_set_01', kol, (0.30, 6.40, 0.52), 0.0, 0.6)
    wstaw('anthurium_botany_01', kol, (0.32, 4.18, 0.52), 0.0, 0.55, tylko='anthurium_botany_01_a')
    sz = Mebel('Szafa_sypialnia', kol)
    sz.s(M['biel_drzwi']).box(0.0, 2.00, W.Y['syp0'], W.Y['syp0'] + 0.60, 0.0, H)
    dr = sz.s(M['dab'], bevel=0.002, seg=1)
    dr.box(0.005, 1.00, W.Y['syp0'] + 0.60, W.Y['syp0'] + 0.62, 0.01, 2.36)
    dr.box(1.00, 1.995, W.Y['syp0'] + 0.63, W.Y['syp0'] + 0.65, 0.01, 2.36)
    sz.s(M['biel_drzwi']).box(0.0, 2.00, W.Y['syp0'] + 0.60, W.Y['syp0'] + 0.66, 2.36, H)
    for x in (0.95, 1.05):
        sz.s(M['mosiadz']).box(x - 0.006, x + 0.006, W.Y['syp0'] + 0.62 + (0.03 if x > 1 else 0), W.Y['syp0'] + 0.632 + (0.03 if x > 1 else 0), 0.85, 1.25)
    sz.gotowe()
    dy = Mebel('Dywan_sypialnia', kol)
    dy.s(M['welna'], bevel=0.006, seg=1).box(0.90, 2.60, 4.15, 6.55, 0.0, 0.014)
    dy.gotowe()
    zaslona(kol, 'Zaslona_syp_L', 1.35, 1.66, W.Y['pln'] - 0.07)
    zaslona(kol, 'Zaslona_syp_P', 2.58, 2.92, W.Y['pln'] - 0.07)
    ML.box('Szyna_syp', M['grafit'], kol, 1.30, 2.97, W.Y['pln'] - 0.10, W.Y['pln'] - 0.04, H - 0.03, H)
    pol = Mebel('Polka_nad_lozkiem', kol)
    pol.s(M['orzech'], bevel=0.003, seg=1).box(0.0, 0.20, 4.75, 5.97, 1.30, 1.33)
    pol.s(M['czarny'], bevel=0.01, seg=2).box(0.02, 0.18, 5.30, 5.48, 1.33, 1.40)
    ksiazki(pol, 4.80, 5.20, 0.01, 0.17, 1.33, os_='y', hmin=0.15, hmax=0.22)
    pol.gotowe()
    wstaw('ceramic_vase_03', kol, (0.10, 5.75, 1.33), 0.0, 0.45)
    wstaw('potted_plant_01', kol, (2.82, 6.72, 0.0), 1.2, 1.0)
    plakat(kol, 'Plakat_syp_1', 'plakat_gory.png', (W.X['syp1'], 5.40, 1.45), (-1, 0, 0), 0.90, 0.68)
    lampa_wiszaca(kol, 'Lampa_sypialnia', W.SUFIT['sypialnia'][0], W.SUFIT['sypialnia'][1], 1.90, 'lampion', r=0.25, moc=35)


def biuro():
    kol = L.kolekcja('M_Biuro')

    def biurko(nazwa, x0, x1, y0, y1):
        b = Mebel(nazwa, kol)
        b.s(M['orzech'], bevel=0.003, seg=1).box(x0, x1, y0, y1, 0.72, 0.745)
        cz = b.s(M['czarny'])
        if x1 - x0 > y1 - y0:
            for x in (x0 + 0.08, x1 - 0.08):
                cz.box(x - 0.03, x + 0.03, y0 + 0.08, y1 - 0.08, 0.0, 0.02)
                cz.box(x - 0.025, x + 0.025, (y0 + y1) / 2 - 0.03, (y0 + y1) / 2 + 0.03, 0.02, 0.72)
            cz.box(x0 + 0.08, x1 - 0.08, (y0 + y1) / 2 - 0.02, (y0 + y1) / 2 + 0.02, 0.66, 0.70)
        else:
            for y in (y0 + 0.08, y1 - 0.08):
                cz.box(x0 + 0.08, x1 - 0.08, y - 0.03, y + 0.03, 0.0, 0.02)
                cz.box((x0 + x1) / 2 - 0.03, (x0 + x1) / 2 + 0.03, y - 0.025, y + 0.025, 0.02, 0.72)
            cz.box((x0 + x1) / 2 - 0.02, (x0 + x1) / 2 + 0.02, y0 + 0.08, y1 - 0.08, 0.66, 0.70)
        b.gotowe()

    def monitor(nazwa, cx, cy, rot):
        m = Mebel(nazwa, kol, loc=(cx, cy, 0.745), rot=(0, 0, rot))
        m.s(M['czarny'], bevel=0.004, seg=1).box(-0.305, 0.305, -0.015, 0.015, 0.10, 0.46)
        m.s(M['ekran']).box(-0.30, 0.30, -0.0165, -0.015, 0.105, 0.455)
        m.s(M['grafit']).box(-0.02, 0.02, 0.02, 0.05, 0.0, 0.25)
        m.s(M['grafit'], bevel=0.005, seg=1).box(-0.11, 0.11, -0.08, 0.10, 0.0, 0.01)
        m.s(M['grafit'], bevel=0.003, seg=1).box(-0.22, 0.22, -0.30, -0.16, 0.0, 0.015)
        m.gotowe()

    def krzeslo_biurowe(nazwa, cx, cy, rot):
        k = Mebel(nazwa, kol, loc=(cx, cy, 0), rot=(0, 0, rot))
        c = k.s(M['czarny'], gladki=True)
        for i in range(5):
            a = 2 * math.pi * i / 5
            c.cyl_os((0, 0, 0.08), (0.30 * math.cos(a), 0.30 * math.sin(a), 0.06), 0.018, n=8)
            c.kula(0.30 * math.cos(a), 0.30 * math.sin(a), 0.03, 0.03, n=10, m=6)
        k.s(M['stal'], gladki=True).cyl(0, 0, 0.025, 0.08, 0.44, n=16)
        k.s(M['grafit'], bevel=0.04, seg=4).box(-0.25, 0.25, -0.25, 0.22, 0.44, 0.52)
        k.s(M['grafit'], bevel=0.04, seg=4).box(-0.23, 0.23, 0.22, 0.27, 0.58, 1.08)
        k.s(M['czarny']).box(-0.03, 0.03, 0.24, 0.27, 0.44, 0.60)
        for x in (-0.26, 0.26):
            k.s(M['czarny'], bevel=0.01, seg=2).box(x - 0.03, x + 0.03, -0.12, 0.12, 0.66, 0.69)
            k.s(M['czarny']).box(x - 0.012, x + 0.012, 0.0, 0.03, 0.48, 0.66)
        k.gotowe()

    biurko('Biurko_1', 3.30, 4.50, 6.17, 6.87)
    biurko('Biurko_2', 3.20, 3.90, 4.30, 5.50)
    monitor('Monitor_1', 3.90, 6.72, math.pi)
    monitor('Monitor_2', 3.35, 4.90, -math.pi / 2)
    krzeslo_biurowe('Krzeslo_biuro_1', 3.92, 5.78, math.pi + 0.15)
    krzeslo_biurowe('Krzeslo_biuro_2', 4.15, 4.85, -math.pi / 2 + 0.2)
    lampa_stolowa(kol, 'Lampka_biuro_1', 4.32, 6.70, 0.745, 'grzyb', moc=8)
    lampa_stolowa(kol, 'Lampka_biuro_2', 3.38, 5.35, 0.745, 'grzyb', moc=8)
    wstaw('calathea_orbifolia_01', kol, (3.42, 6.70, 0.745), 0.0, 0.6, tylko='calathea_orbifolia_01_b')
    rg = Mebel('Regal_biuro', kol)
    rx0, rx1, ry0, ry1 = 3.24, 4.16, W.Y['biu0'], W.Y['biu0'] + 0.35
    w = rg.s(M['orzech'], bevel=0.002, seg=1)
    w.box(rx0, rx0 + 0.02, ry0, ry1, 0.0, 2.02)
    w.box(rx1 - 0.02, rx1, ry0, ry1, 0.0, 2.02)
    for z in (0.0, 0.40, 0.78, 1.16, 1.54, 2.00):
        w.box(rx0, rx1, ry0, ry1, z, z + 0.02)
    for i, z in enumerate((0.02, 0.42, 0.80, 1.18, 1.56)):
        if i == 2:
            ksiazki(rg, rx0 + 0.03, rx0 + 0.45, ry0 + 0.02, ry1 - 0.02, z, hmin=0.20, hmax=0.30)
        else:
            ksiazki(rg, rx0 + 0.03, rx1 - 0.03, ry0 + 0.02, ry1 - 0.02, z, hmin=0.20, hmax=0.32, przerwa=0.12)
    rg.gotowe()
    wstaw('brass_vase_02', kol, (3.95, ry0 + 0.17, 0.80), 0.0, 0.5)
    wstaw('potted_plant_02', kol, (3.70, ry0 + 0.17, 2.02), 0.0, 0.8)
    sw = Mebel('Szafa_wneka', kol)
    sw.s(M['biel_drzwi']).box(W.X['wneka0'], W.X['biu1'], W.Y['wneka0'], W.Y['biu0'] - 0.02, 0.0, H)
    f = sw.s(M['orzech'], bevel=0.0015, seg=1)
    f.box(W.X['wneka0'] + 0.003, (W.X['wneka0'] + W.X['biu1']) / 2 - 0.0015, W.Y['biu0'] - 0.02, W.Y['biu0'], 0.01, 2.36)
    f.box((W.X['wneka0'] + W.X['biu1']) / 2 + 0.0015, W.X['biu1'] - 0.003, W.Y['biu0'] - 0.02, W.Y['biu0'], 0.01, 2.36)
    f.box(W.X['wneka0'], W.X['biu1'], W.Y['biu0'] - 0.02, W.Y['biu0'], 2.363, H)
    xm = (W.X['wneka0'] + W.X['biu1']) / 2
    for x in (xm - 0.04, xm + 0.04):
        sw.s(M['mosiadz']).cyl_os((x, W.Y['biu0'], 1.05), (x, W.Y['biu0'] + 0.025, 1.05), 0.012, n=12)
    sw.gotowe()
    pl = Mebel('Polki_biuro', kol)
    for z in (1.25, 1.60):
        pl.s(M['orzech'], bevel=0.003, seg=1).box(W.X['biu0'], W.X['biu0'] + 0.22, 4.35, 5.45, z, z + 0.025)
        ksiazki(pl, 4.40, 4.85, W.X['biu0'] + 0.01, W.X['biu0'] + 0.20, z + 0.025, os_='y', hmin=0.15, hmax=0.24)
    pl.gotowe()
    wstaw('ceramic_vase_04', kol, (W.X['biu0'] + 0.11, 5.20, 1.275), 0.0, 0.5)
    plakat(kol, 'Plakat_biuro_1', 'plakat_linie.png', (W.X['biu1'], 5.70, 1.50), (-1, 0, 0), 0.70, 0.52)
    plakat(kol, 'Plakat_biuro_2', 'plakat_matisse_granat.png', (W.X['biu1'], 4.95, 1.50), (-1, 0, 0), 0.40, 0.53)
    ro = Mebel('Roleta_biuro', kol)
    ro.s(M['zaslona']).box(3.26, 4.12, W.Y['pln'] + 0.02, W.Y['pln'] + 0.025, 1.45, 2.18)
    ro.s(M['grafit']).cyl_os((3.26, W.Y['pln'] + 0.03, 2.20), (4.12, W.Y['pln'] + 0.03, 2.20), 0.02, n=12)
    ro.gotowe()
    dy = Mebel('Dywan_biuro', kol)
    dy.s(M['juta'], bevel=0.005, seg=1).box(3.55, 4.95, 4.40, 6.05, 0.0, 0.01)
    dy.gotowe()
    lampa_wiszaca(kol, 'Lampa_biuro', W.SUFIT['biuro'][0], W.SUFIT['biuro'][1], 1.95, 'grzyb', r=0.22, moc=35)


def lazienka():
    kol = L.kolekcja('M_Lazienka')
    x0, x1 = W.X['laz0'], W.X['laz1']
    yp = 2.20
    t = 0.01
    p = Mebel('Plytki_lazienka', kol)
    tr_x, tr_y, ze_x, ze_y = p.s(M['trawertyn_x']), p.s(M['trawertyn_y']), p.s(M['zellige_x']), p.s(M['zellige_y'])
    tr_y.box(x0, x0 + t, 0.0, yp, 0.0, H)
    ze_y.box(x0, x0 + t, yp, W.Y['laz1'], 0.0, H)
    ze_x.box(x0, x1, W.Y['laz1'] - t, W.Y['laz1'], 0.0, H)
    ze_y.box(x1 - t, x1, yp, W.Y['laz1'], 0.0, H)
    tr_y.box(x1 - t, x1, 2.06, yp, 0.0, H)
    tr_y.box(x1 - t, x1, 0.0, 1.15, 0.0, H)
    tr_y.box(x1 - t, x1, 1.15, 2.06, 2.05, H)
    tr_x.box(x0, x1, 0.0, t, 0.0, H)
    p.gotowe()
    pr = Mebel('Pralka_suszarka', kol)
    for i, (a, b) in enumerate(((0.215, 0.81), (0.82, 1.405))):
        pr.s(M['agd'], bevel=0.008, seg=2).box(a, b, 0.03, 0.60, 0.0, 0.85)
        c = (a + b) / 2
        pr.s(M['chrom'], gladki=True).cyl_os((c, 0.60, 0.42), (c, 0.625, 0.42), 0.20, n=40)
        pr.s(M['czarne_szklo'], gladki=True).cyl_os((c, 0.62, 0.42), (c, 0.628, 0.42), 0.16, n=40)
        pr.s(M['grafit']).box(a + 0.02, b - 0.02, 0.599, 0.602, 0.74, 0.82)
    pr.s(M['orzech'], bevel=0.003, seg=1).box(x0, 1.44, 0.0, 0.62, 0.86, 0.90)
    pr.s(M['orzech'], bevel=0.002, seg=1).box(1.415, 1.44, 0.0, 0.62, 0.0, 0.86)
    pr.gotowe()
    wstaw('wicker_basket_01', kol, (1.15, 0.30, 0.90), 0.0, 1.2)
    wstaw('potted_plant_04', kol, (0.36, 0.20, 0.90), 0.0, 0.8)
    rc = Mebel('Recznik_drabinka', kol)
    rc.s(M['len_owies'], bevel=0.01, seg=2).box(0.48, 0.82, 0.07, 0.11, 1.55, 2.05)
    rc.s(M['len_owies'], bevel=0.01, seg=2).box(0.48, 0.82, 0.04, 0.11, 2.03, 2.07)
    rc.gotowe()
    wc = Mebel('WC', kol)
    wc.s(M['trawertyn_y']).box(x1 - 0.20, x1 - t, 0.0, 1.12, 0.0, 1.12)
    wc.s(M['orzech'], bevel=0.003, seg=1).box(x1 - 0.22, x1 - t, 0.0, 1.12, 1.12, 1.15)
    wy = 0.86
    wc.s(M['ceramika'], bevel=0.09, seg=6).box(x1 - 0.74, x1 - 0.20, wy - 0.18, wy + 0.18, 0.26, 0.40)
    wc.s(M['ceramika'], bevel=0.02, seg=3).box(x1 - 0.73, x1 - 0.23, wy - 0.175, wy + 0.175, 0.40, 0.42)
    wc.s(M['mosiadz'], bevel=0.004, seg=2).box(x1 - 0.205, x1 - 0.20, wy - 0.12, wy + 0.12, 0.92, 1.08)
    wc.gotowe()
    wstaw('ceramic_vase_03', kol, (x1 - 0.12, 0.25, 1.15), 0.0, 0.5)
    wstaw('decorative_book_set_01', kol, (x1 - 0.11, 0.70, 1.15), 0.0, 0.55)
    um = Mebel('Umywalka', kol)
    um.s(M['orzech'], bevel=0.003, seg=1).box(x0 + t, x0 + 0.46, 1.50, 2.10, 0.40, 0.82)
    um.s(M['orzech_j'], bevel=0.002, seg=1).box(x0 + 0.46, x0 + 0.472, 1.505, 1.795, 0.42, 0.80)
    um.s(M['orzech_j'], bevel=0.002, seg=1).box(x0 + 0.46, x0 + 0.472, 1.805, 2.095, 0.42, 0.80)
    for y in (1.77, 1.83):
        um.s(M['mosiadz']).box(x0 + 0.472, x0 + 0.49, y - 0.006, y + 0.006, 0.62, 0.76)
    ML.obrot(um.s(M['ceramika'], gladki=True), x0 + 0.27, 1.80,
             [(0, 0), (0.10, 0), (0.18, 0.04), (0.20, 0.12), (0.19, 0.125), (0.17, 0.05), (0.09, 0.02), (0, 0.02)], n=48, z0=0.82)
    b = um.s(M['mosiadz'], gladki=True)
    b.cyl(x0 + 0.06, 1.80, 0.022, 0.82, 0.86, n=16)
    b.cyl_os((x0 + 0.06, 1.80, 0.86), (x0 + 0.06, 1.80, 1.10), 0.012, n=12)
    b.cyl_os((x0 + 0.06, 1.80, 1.10), (x0 + 0.24, 1.80, 1.10), 0.012, n=12)
    b.cyl_os((x0 + 0.24, 1.80, 1.10), (x0 + 0.24, 1.80, 1.05), 0.010, n=12)
    um.gotowe()
    lu = Mebel('Lustro_lazienka', kol, loc=(x0 + t, 1.80, 1.46), rot=(0, math.pi / 2, 0))
    ML.obrot(lu.s(M['mosiadz'], gladki=True), 0, 0, [(0.0, 0.0), (0.30, 0.0), (0.30, 0.025), (0.0, 0.025)], n=64)
    ML.obrot(lu.s(M['lustro'], gladki=True), 0, 0, [(0.0, 0.025), (0.285, 0.025), (0.285, 0.027), (0.0, 0.027)], n=64)
    lu.rot = (0, math.pi / 2, 0)
    lu.loc = (x0 + t, 1.80, 1.46)
    lu.gotowe()
    ki = Mebel('Kinkiet_lazienka', kol)
    ki.s(M['mosiadz']).box(x0 + t, x0 + 0.05, 1.70, 1.90, 1.93, 1.97)
    ki.s(M['opal'], gladki=True).kula(x0 + 0.08, 1.80, 1.95, 0.05, n=24, m=12)
    ki.gotowe()
    ML.swiatlo_punkt('Kinkiet_lazienka_L', kol, (x0 + 0.10, 1.80, 1.93), 12, CIEPLE, r=0.04)
    pr = Mebel('Prysznic', kol)
    pr.s(M['szklo_cien']).box(x0 + t, 1.10, yp - 0.004, yp + 0.004, 0.0, 2.00)
    m = pr.s(M['mosiadz'])
    m.box(x0 + t, x0 + 0.03, yp - 0.012, yp + 0.012, 0.0, 2.00)
    m.box(x0 + t, 1.10, yp - 0.006, yp + 0.006, 2.00, 2.02)
    pr.s(M['mosiadz'], gladki=True).cyl_os((1.09, yp, 1.99), (1.09, W.Y['laz1'] - t, 1.99), 0.008, n=12)
    g = pr.s(M['mosiadz'], gladki=True)
    yd = 2.70
    g.box(x0 + t, x0 + 0.07, yd - 0.15, yd + 0.15, 0.78, 0.84)
    g.cyl_os((x0 + 0.07, yd - 0.12, 0.81), (x0 + 0.10, yd - 0.12, 0.81), 0.022, n=16)
    g.cyl_os((x0 + 0.07, yd + 0.12, 0.81), (x0 + 0.10, yd + 0.12, 0.81), 0.022, n=16)
    g.cyl_os((x0 + 0.05, yd, 0.84), (x0 + 0.05, yd, 2.10), 0.012, n=12)
    g.cyl_os((x0 + 0.05, yd, 2.10), (x0 + 0.32, yd, 2.10), 0.012, n=12)
    g.cyl(x0 + 0.32, yd, 0.125, 2.07, 2.085, n=40)
    g.cyl_os((x0 + 0.05, yd + 0.05, 1.30), (x0 + 0.10, yd + 0.05, 1.45), 0.014, n=12)
    pr.s(M['mosiadz']).box(0.65, 0.75, 2.55, 2.65, 0.0, 0.003)
    pr.s(M['mosiadz']).box(x0 + t, x0 + 0.12, 2.85, 3.05, 1.10, 1.115)
    pr.gotowe()
    for i, (y, mat) in enumerate(((2.90, M['ceramika_kremowa']), (2.97, M['czarny']), (3.03, M['terakota']))):
        mm = Mebel(f'Butelka_{i}', kol)
        ML.obrot(mm.s(mat, gladki=True), x0 + 0.06, y, [(0, 0), (0.028, 0), (0.028, 0.16), (0.012, 0.19), (0.012, 0.21), (0, 0.21)], n=20, z0=1.115)
        mm.gotowe()
    wi = Mebel('Wieszaki_lazienka', kol)
    for y in (0.15, 0.30):
        wi.s(M['mosiadz'], gladki=True).cyl_os((x1 - t, y, 1.70), (x1 - 0.07, y, 1.72), 0.01, n=12)
    wi.s(M['len_bialy'], bevel=0.02, seg=3).box(x1 - 0.09, x1 - 0.03, 0.08, 0.38, 1.20, 1.70)
    wi.gotowe()
    dy = Mebel('Dywanik_lazienka', kol)
    dy.s(M['len_oliwka'], bevel=0.01, seg=2).box(0.70, 1.30, 1.30, 1.90, 0.0, 0.012)
    dy.gotowe()
    lampa_wiszaca(kol, 'Lampa_lazienka', W.SUFIT['lazienka'][0], W.SUFIT['lazienka'][1], H - 0.30, 'kula', r=0.13, moc=30)


def swiatlo_dzienne():
    sc = bpy.context.scene
    w = sc.world
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_WORLD':
            nt.nodes.remove(n)
    sky = nt.nodes.new('ShaderNodeTexSky')
    sky.sky_type = 'NISHITA' if 'NISHITA' in [i.identifier for i in sky.bl_rna.properties['sky_type'].enum_items] else sky.sky_type
    el, az = math.radians(14), math.radians(305)
    try:
        sky.sun_elevation = el
        sky.sun_rotation = az
        sky.sun_intensity = 0.6
        sky.altitude = 200
    except Exception:
        pass
    bg = nt.nodes.new('ShaderNodeBackground')
    bg.inputs['Strength'].default_value = 0.25
    out = nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])
    kol = L.kolekcja('M_Swiatlo')
    d = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
    sd = bpy.data.lights.new('Slonce', 'SUN')
    sd.energy = 3.5
    sd.angle = math.radians(1.5)
    sd.color = (1.0, 0.80, 0.58)
    so = bpy.data.objects.new('Slonce', sd)
    so.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    kol.objects.link(so)
    for nazwa, (x0, x1) in (('Okno_salon', (6.00, 7.56)), ('Okno_syp', (1.64, 2.58)), ('Okno_biuro', (3.26, 4.12))):
        ld = bpy.data.lights.new(nazwa + '_portal', 'AREA')
        ld.shape = 'RECTANGLE'
        ld.size = x1 - x0
        ld.size_y = 2.1
        ld.cycles.is_portal = True
        ob = bpy.data.objects.new(nazwa + '_portal', ld)
        ob.location = ((x0 + x1) / 2, W.Y['pln'] + 0.16, 1.12)
        ob.rotation_euler = (-math.pi / 2, 0, 0)
        kol.objects.link(ob)


def kamery():
    kol = L.kolekcja('M_Kamery')

    def kam(nazwa, loc, cel, lens=18, shift_y=0.0):
        cd = bpy.data.cameras.new(nazwa)
        cd.lens = lens
        cd.clip_start = 0.05
        cd.clip_end = 60
        cd.shift_y = shift_y
        ob = bpy.data.objects.new(nazwa, cd)
        ob.location = loc
        d = Vector(cel) - Vector(loc)
        ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        kol.objects.link(ob)

    kam('R_salon_od_kuchni', (5.50, 2.10, 1.50), (6.90, 6.40, 1.00), lens=17)
    kam('R_salon_od_balkonu', (5.50, 6.95, 1.55), (7.10, 2.20, 0.95), lens=16)
    kam('R_kuchnia', (5.42, 3.05, 1.60), (7.30, 0.75, 1.10), lens=16)
    kam('R_jadalnia', (5.45, 5.20, 1.40), (7.60, 2.60, 0.85), lens=18)
    kam('R_sypialnia', (2.95, 3.45, 1.55), (0.60, 5.70, 0.85), lens=16)
    kam('R_sypialnia_szafa', (0.55, 6.85, 1.55), (1.80, 3.40, 0.95), lens=16)
    kam('R_biuro', (5.00, 3.40, 1.55), (3.70, 6.40, 0.90), lens=16)
    kam('R_lazienka', (1.78, 0.80, 1.65), (0.35, 2.65, 1.00), lens=14)
    kam('R_lazienka_pralka', (1.05, 2.95, 1.70), (1.10, 0.05, 0.75), lens=14)
    kam('R_przedpokoj', (5.10, 2.25, 1.55), (2.70, 0.25, 1.00), lens=15)


def main():
    bpy.ops.wm.open_mainfile(filepath=WEJSCIE)
    for nazwa in ('V2_Wymiary', 'V2_Instalacje'):
        k = bpy.data.collections.get(nazwa)
        if k:
            k.hide_render = True
            k.hide_viewport = True
    materialy()
    wykonczenie()
    kuchnia()
    jadalnia()
    salon()
    przedpokoj()
    sypialnia()
    biuro()
    lazienka()
    swiatlo_dzienne()
    kamery()
    bpy.ops.file.make_paths_absolute()
    bpy.ops.wm.save_as_mainfile(filepath=PLIK)
    print('ZAPISANO', PLIK)


main()
