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
LAZ = os.environ.get('LAZ', 'A')
PLIK = os.path.join(TU, 'mieszkanie_v2_meble.blend' if LAZ == 'A' else f'mieszkanie_v2_meble_{LAZ}.blend')
OBRAZY = os.path.join(TU, 'obrazy')
ASSETS = os.path.join(TU, 'assets')
H = W.H
RND = random.Random(7)
M = {}
CIEPLE = (1.0, 0.74, 0.48)
BAR = dict(x0=6.44, y0=2.55, y1=3.185, blat='marmur')
HOKER = dict(siedzisko=0.65)
BIURKA = ((4.40, 5.60), (5.60, 6.80))
SZAFA_HOL = 3.345
LAWKA = dict(x0=3.40, x1=4.00, gl=0.35, h=0.45)
WIESZAK = dict(szer=0.60, wys=0.40, gl=0.20, z=1.50)
SOFA = dict(xf=6.73, xb=7.67, y0=3.78, y1=6.24, nogi=0.14, opar=0.90)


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
    M['dab_biurko'] = ML.tex('M_dab_biurko', 'white_oak_veneer', 'white_oak_veneer_diff_2k.jpg', 0.8, tint=(0.66, 0.60, 0.52), szary=True, **dab)
    M['gres_jodelka'] = ML.tex('M_gres_jodelka', 'herringbone_parquet', 'cieply_diff_2k.jpg', 1.15,
                               rough_img='mat_rough_2k.jpg', nor_img='herringbone_parquet_nor_gl_2k.jpg', nor_moc=0.5,
                               tint=(1.0, 0.86, 0.68), coat=0.25)
    M['marmur'] = ML.tex('M_marmur', 'marble_01', 'marble_01_diff_2k.jpg', 1.0, rough_img='marble_01_rough_2k.jpg',
                         nor_img='marble_01_nor_gl_2k.jpg', nor_moc=0.1, tint=(1.0, 0.98, 0.95), rough=0.18, coat=0.4)
    M['terrazzo'] = ML.tex('M_terrazzo', 'terrazzo_tiles', 'terrazzo_tiles_diff_2k.jpg', 1.2,
                           rough_img='terrazzo_tiles_rough_2k.jpg', nor_img='terrazzo_tiles_nor_gl_2k.jpg', nor_moc=0.3,
                           tint=(1.0, 0.96, 0.90))
    lin = dict(nor_img='rough_linen_nor_gl_2k.jpg', nor_moc=0.8, rough=0.9, sheen=0.4, szary=True)
    M['sofa'] = ML.tex('M_sofa', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.12, tint=(0.80, 0.72, 0.60),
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
    M['welur_zielony'] = ML.pbr('M_welur_zielony', (0.02, 0.075, 0.04), rough=0.55, sheen=0.4)
    M['skora'] = ML.pbr('M_skora_kremowa', (0.72, 0.66, 0.56), rough=0.5, coat=0.15)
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
    M['papier'] = ML.pbr('M_papier_lampa', (0.96, 0.88, 0.74), rough=0.9, emis=0.5, emis_kolor=CIEPLE, transm=0.3)
    M['opal'] = ML.pbr('M_szklo_opal', (0.95, 0.92, 0.86), rough=0.3, emis=1.2, emis_kolor=CIEPLE)
    M['led'] = ML.pbr('M_led', (1.0, 0.8, 0.6), emis=8.0, emis_kolor=CIEPLE)
    M['materac'] = ML.pbr('M_materac', (0.86, 0.85, 0.82), rough=0.9)
    M['filc'] = ML.pbr('M_filc_czarny', (0.02, 0.02, 0.02), rough=1.0)
    M['trawa'] = ML.pbr('M_trawa', (0.10, 0.18, 0.06), rough=1.0)
    M['beton'] = ML.pbr('M_beton', (0.45, 0.44, 0.42), rough=0.9)
    M['zaplecze'] = ML.tex('M_zaplecze_marmur', 'marble_01', 'marble_01_diff_2k.jpg', 1.0, rough_img='marble_01_rough_2k.jpg',
                           nor_img='marble_01_nor_gl_2k.jpg', nor_moc=0.1, tint=(1.0, 0.98, 0.95), rough=0.22, coat=0.3)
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
        ob.data.materials.append(M['gres_jodelka'] if ob.name == 'Podloga_lazienka' else M['jodelka'])
    for ob in bpy.data.collections['V2_Sufit'].objects:
        ob.data.materials.clear()
        ob.data.materials.append(M['sufit'])
    gl = bpy.data.objects.get('Grzejnik_lazienka')
    if gl and LAZ == 'A':
        gl.location.x += 0.50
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


def doniczka(kol, nazwa, x, y, r, h, mat='ceramika_kremowa', nogi=0.0):
    d = Mebel(nazwa, kol)
    z0 = nogi
    if nogi:
        for k in range(3):
            a = k * 2 * math.pi / 3 + 0.5
            d.s(M['orzech'], gladki=True).cyl_os((x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, 0.0),
                                                 (x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6, nogi + 0.02), 0.012, n=10)
    ML.obrot(d.s(M[mat], gladki=True), x, y, [(0, 0), (r * 0.78, 0), (r * 0.96, h * 0.85), (r, h), (r - 0.012, h), (r - 0.012, h - 0.03), (0, h - 0.03)], n=48, z0=z0)
    ML.obrot(d.s(M['ciemny_braz'], gladki=True), x, y, [(0, 0), (r - 0.014, 0), (r - 0.014, 0.004), (0, 0.004)], n=48, z0=z0 + h - 0.035)
    d.gotowe()
    return z0 + h - 0.035


def kuchnia():
    kol = L.kolekcja('M_Kuchnia')
    meb = Mebel('Kuchnia', kol)
    fr = meb.s(M['orzech'], bevel=0.0015, seg=1)
    kor = meb.s(M['grafit'])
    blat = meb.s(M['marmur'], bevel=0.003, seg=2)
    uch = meb.s(M['mosiadz'], bevel=0.002, seg=1)
    Z_COK, Z_BLAT, GR = 0.08, 0.88, 0.028
    ZB = Z_BLAT + GR
    Z_G0, Z_G1 = 1.48, 2.48
    G = 0.003
    yf = 0.62

    def front_pd(x0, x1, z0, z1, uchwyt='poziomy'):
        fr.box(x0 + G, x1 - G, yf - 0.019, yf, z0 + G, z1 - G)
        if uchwyt == 'poziomy':
            c = (x0 + x1) / 2
            uch.box(c - 0.094, c + 0.094, yf, yf + 0.018, z1 - 0.05, z1 - 0.038)
        elif uchwyt == 'pion_dol':
            uch.box(x1 - 0.045, x1 - 0.033, yf, yf + 0.018, z1 - 0.23, z1 - 0.04)
        elif uchwyt == 'pion_gora':
            uch.box(x1 - 0.045, x1 - 0.033, yf, yf + 0.018, z0 + 0.04, z0 + 0.23)

    kor.box(5.12, 7.04, 0.0, 0.55, 0.0, Z_COK)
    fr.box(5.12, 5.24, 0.0, yf, 0.0, H)
    kor.box(5.24, 5.84, 0.0, yf - 0.019, Z_COK, H)
    front_pd(5.24, 5.84, Z_COK, Z_BLAT, 'pion_gora')
    front_pd(5.24, 5.84, Z_BLAT, 2.08, 'pion_dol')
    front_pd(5.24, 5.84, 2.08, Z_G1, 'brak')
    fr.box(5.24, 5.84, yf - 0.019, yf, Z_G1, H)
    kor.box(5.84, 7.04, 0.0, yf - 0.019, Z_COK, Z_BLAT)
    front_pd(5.84, 6.44, Z_COK, Z_BLAT, 'poziomy')
    front_pd(6.44, 7.04, Z_COK, Z_BLAT, 'poziomy')
    blat.box(5.84, 7.04, 0.0, 0.635, Z_BLAT, ZB)
    meb.s(M['kompozyt'], bevel=0.008, seg=2).box(6.46, 7.02, 0.075, 0.535, ZB, ZB + 0.004)
    meb.s(M['kompozyt_ciemny'], bevel=0.02, seg=3).box(6.49, 6.99, 0.10, 0.51, ZB + 0.004, ZB + 0.0045)
    b = meb.s(M['mosiadz'], gladki=True)
    b.cyl(6.74, 0.05, 0.025, ZB, ZB + 0.05, n=20)
    b.cyl_os((6.74, 0.05, ZB), (6.74, 0.05, ZB + 0.36), 0.014, n=16)
    b.cyl_os((6.74, 0.05, ZB + 0.36), (6.74, 0.22, ZB + 0.36), 0.013, n=16)
    b.cyl_os((6.74, 0.22, ZB + 0.36), (6.74, 0.22, ZB + 0.27), 0.015, n=16)
    b.box(6.775, 6.79, 0.04, 0.06, ZB + 0.10, ZB + 0.18)
    kor.box(5.84, 6.44, 0.0, 0.35, Z_G0, H)
    fr.box(5.84 + G, 6.44 - G, 0.35, 0.369, Z_G0 + G, Z_G1 - G)
    uch.box(6.44 - 0.045, 6.44 - 0.033, 0.369, 0.387, Z_G0 + 0.04, Z_G0 + 0.23)
    fr.box(5.84, 6.44, 0.35, 0.369, Z_G1, H)
    Z_ZL1 = Z_G0 + 0.60
    kor.box(6.44, 7.04, 0.0, 0.35, Z_G0, Z_ZL1)
    fr.box(6.44 + G, 7.04 - G, 0.35, 0.369, Z_G0 + G, Z_ZL1 - G)
    uch.box(6.44 + 0.033, 6.44 + 0.045, 0.369, 0.387, Z_G0 + 0.04, Z_G0 + 0.23)
    kor.box(6.44, 6.458, 0.0, 0.35, Z_ZL1, Z_G1)
    kor.box(7.022, 7.04, 0.0, 0.35, Z_ZL1, 2.22)
    kor.box(7.022, 7.04, 0.0, 0.18, 2.22, Z_G1)
    kor.box(6.458, 7.022, 0.0, 0.018, Z_ZL1, Z_G1)
    kor.box(6.44, 7.04, 0.0, 0.35, Z_G1 - 0.018, H)
    rama = meb.s(M['orzech'], bevel=0.002, seg=1)
    fa, fb, za, zz = 6.44 + G, 7.04 - G, Z_ZL1 + G, Z_G1 - G
    rama.box(fa, fb, 0.35, 0.369, za, za + 0.045)
    rama.box(fa, fb, 0.35, 0.369, zz - 0.045, zz)
    rama.box(fa, fa + 0.045, 0.35, 0.369, za, zz)
    rama.box(fb - 0.045, fb, 0.35, 0.369, za, zz)
    meb.s(M['plecionka']).box(fa + 0.04, fb - 0.04, 0.357, 0.360, za + 0.04, zz - 0.04)
    uch.box(6.44 + 0.033, 6.44 + 0.045, 0.369, 0.387, Z_ZL1 + 0.06, Z_ZL1 + 0.16)
    fr.box(6.44, 7.04, 0.35, 0.369, Z_G1, H)
    xw0, xw1 = 7.205, 7.84
    xf = xw0 + 0.015

    def front_wsch(y0, y1, z0, z1, uchwyt='poziomy'):
        fr.box(xf - 0.019, xf, y0 + G, y1 - G, z0 + G, z1 - G)
        c = (y0 + y1) / 2
        if uchwyt == 'poziomy':
            uch.box(xf - 0.018, xf, c - 0.094, c + 0.094, z1 - 0.05, z1 - 0.038)
        elif uchwyt == 'pion_dol':
            uch.box(xf - 0.018, xf, y0 + 0.033, y0 + 0.045, z1 - 0.23, z1 - 0.04)
        elif uchwyt == 'pion_gora':
            uch.box(xf - 0.018, xf, y0 + 0.033, y0 + 0.045, z0 + 0.04, z0 + 0.23)

    ya, yb = W.Y['szacht1'], 2.55
    kor.box(xw0 + 0.05, xw1, ya, yb, 0.0, Z_COK)
    kor.box(xf, xw1, ya, yb, Z_COK, Z_BLAT)
    front_wsch(0.65, 1.05, Z_COK, Z_BLAT, 'pion_dol')
    front_wsch(1.05, 1.65, Z_COK, 0.22, 'poziomy')
    meb.s(M['czarne_szklo'], bevel=0.002, seg=1).box(xf - 0.02, xf, 1.055, 1.645, 0.225, 0.82)
    meb.s(M['stal'], gladki=True).cyl_os((xf - 0.04, 1.10, 0.78), (xf - 0.04, 1.60, 0.78), 0.008, n=12)
    for z0, z1 in ((Z_COK, 0.36), (0.36, 0.62), (0.62, Z_BLAT)):
        front_wsch(1.65, 2.25, z0, z1, 'poziomy')
    front_wsch(2.25, 2.55, Z_COK, Z_BLAT, 'pion_dol')
    blat.box(xw0, xw1, ya, yb, Z_BLAT, ZB)
    meb.s(M['czarne_szklo'], bevel=0.003, seg=1).box(7.26, 7.77, 1.06, 1.64, ZB, ZB + 0.005)
    kor.box(7.47, xw1, ya, yb, Z_G0, H)
    for y0, y1 in ((0.65, 1.05), (1.05, 1.65), (1.65, 2.05), (2.05, 2.45)):
        z0 = Z_G0 + (0.06 if (y0, y1) == (1.05, 1.65) else 0.0)
        fr.box(7.451, 7.47, y0 + G, y1 - G, z0 + G, Z_G1 - G)
        uy = y1 - 0.045 if (y0, y1) == (1.65, 2.05) else y0 + 0.033
        uch.box(7.433, 7.451, uy, uy + 0.012, z0 + 0.04, z0 + 0.23)
    fr.box(7.451, 7.47, 2.45, yb, Z_G0, H)
    fr.box(7.451, 7.47, ya, 2.45, Z_G1, H)
    meb.s(M['czarne_szklo'], bevel=0.002, seg=1).box(7.30, 7.47, 1.06, 1.64, Z_G0 - 0.002, Z_G0 + 0.06)
    meb.s(M['orzech'], bevel=0.0015, seg=1).box(7.45, xw1, 2.55, 2.57, Z_G0, H)
    meb.s(M['led']).box(5.86, 7.02, 0.30, 0.33, Z_G0 - 0.006, Z_G0 - 0.002)
    meb.s(M['led']).box(7.50, 7.53, 0.67, 2.53, Z_G0 - 0.006, Z_G0 - 0.002)
    tz = meb.s(M['zaplecze'], bevel=0.001, seg=1)
    tz.box(5.84, 7.04, 0.0, 0.008, ZB, Z_G0)
    tz.box(7.032, 7.04, 0.0, 0.635, ZB, Z_G0)
    tz.box(xw1 - 0.008, xw1, ya, yb, ZB, Z_G0)
    meb.s(M['agd'], bevel=0.003, seg=1).box(7.025, 7.032, 0.20, 0.40, 2.25, 2.45)
    meb.gotowe()
    ML.swiatlo_punkt('LED_pd', kol, (6.44, 0.31, Z_G0 - 0.01), 32, CIEPLE, typ='AREA', rozmiar=(1.16, 0.03))
    ML.swiatlo_punkt('LED_wsch', kol, (7.515, 1.60, Z_G0 - 0.01), 45, CIEPLE, typ='AREA', rozmiar=(0.03, 1.86))
    d = Mebel('Kuchnia_dodatki', kol)
    ML.obrot(d.s(M['czarny'], gladki=True), 7.58, 2.40, [(0, 0), (0.09, 0), (0.09, 0.30), (0.0, 0.30)], n=6, z0=ZB)
    d.s(M['orzech'], bevel=0.004, seg=2).box(7.62, 7.83, 1.72, 2.10, ZB, ZB + 0.02)
    ML.obrot(d.s(M['ceramika_kremowa'], gladki=True), 7.62, 0.85, [(0, 0), (0.07, 0), (0.08, 0.10), (0.06, 0.16), (0, 0.16)], n=24, z0=ZB)
    ML.obrot(d.s(M['stal'], gladki=True), 7.62, 1.22, [(0, 0), (0.10, 0), (0.10, 0.12), (0, 0.12)], n=24, z0=ZB + 0.005)
    d.gotowe()
    wstaw('wooden_bowl_01', kol, (6.10, 0.35, ZB), 0.0, 1.0)
    wstaw('ceramic_vase_04', kol, (5.93, 0.10, ZB), 0.0, 0.6)
    lampa_wiszaca(kol, 'Lampa_kuchnia', 6.20, 1.60, 2.02, 'kula', r=0.145, moc=30)


def jadalnia():
    kol = L.kolekcja('M_Jadalnia')
    x0, x1, y0, y1 = BAR['x0'], W.X['wsch'], BAR['y0'], BAR['y1']
    Z_COK, Z_BLAT, gr = 0.08, 0.88, 0.028
    zb = Z_BLAT
    G = 0.003
    yk = y0 + 0.019
    yt = yk + 0.37
    xs = x0 + 0.02
    meb = Mebel('Polwysep', kol)
    meb.s(M[BAR['blat']], bevel=0.003, seg=2).box(x0, x1, y0, y1, Z_BLAT, Z_BLAT + gr)
    kor = meb.s(M['grafit'])
    kor.box(xs, x1, yk, yt, Z_COK, Z_BLAT)
    kor.box(xs, x1, yk + 0.03, yt, 0.0, Z_COK)
    fr = meb.s(M['orzech'], bevel=0.0015, seg=1)
    fr.box(xs + G, xs + 0.60 - G, y0, yk, Z_COK + G, Z_BLAT - G)
    fr.box(xs + 0.60 + G, 7.205 - G, y0, yk, Z_COK + G, Z_BLAT - G)
    meb.s(M['mosiadz'], bevel=0.002, seg=1).box(xs + 0.60 - 0.045, xs + 0.60 - 0.033, y0 - 0.018, y0, Z_BLAT - 0.23, Z_BLAT - 0.04)
    filc = meb.s(M['filc'])
    sl = meb.s(M['orzech'])
    filc.box(xs, x1, yt, yt + 0.01, 0.0, Z_BLAT)
    x = xs + 0.006
    while x + 0.027 <= x1:
        sl.box(x, x + 0.027, yt + 0.01, yt + 0.021, 0.0, Z_BLAT)
        x += 0.04
    filc.box(x0 + 0.011, xs, y0, yt + 0.021, 0.0, Z_BLAT)
    y = y0 + 0.006
    while y + 0.027 <= yt + 0.021:
        sl.box(x0, x0 + 0.011, y, y + 0.027, 0.0, Z_BLAT)
        y += 0.04
    meb.gotowe()
    zb = Z_BLAT + gr

    def hoker(nazwa, cx, cy, rot):
        k = Mebel(nazwa, kol, loc=(cx, cy, 0), rot=(0, 0, rot))
        w = k.s(M['czarny'], gladki=True)
        hs = HOKER['siedzisko']
        for x in (-0.17, 0.17):
            for y in (-0.17, 0.17):
                w.cyl_os((x * 1.10, y * 1.10, 0.0), (x, y, hs - 0.04), 0.011, n=10)
        for x in (-0.18, 0.18):
            w.cyl_os((x, -0.19, 0.27), (x, 0.19, 0.27), 0.008, n=8)
        w.cyl_os((-0.19, -0.19, 0.27), (0.19, -0.19, 0.27), 0.008, n=8)
        k.s(M['ciemny_braz'], bevel=0.005, seg=2).box(-0.19, 0.19, -0.19, 0.19, hs - 0.04, hs - 0.02)
        k.s(M['skora'], bevel=0.02, seg=3).box(-0.18, 0.18, -0.19, 0.18, hs - 0.02, hs + 0.03)
        k.s(M['ciemny_braz'], bevel=0.006, seg=2).box(-0.19, 0.19, 0.17, 0.20, hs + 0.02, hs + 0.30)
        k.s(M['plecionka']).box(-0.16, 0.16, 0.168, 0.170, hs + 0.05, hs + 0.27)
        k.gotowe()

    hoker('Hoker_1', 6.82, y1 + 0.13, 0.0)
    hoker('Hoker_2', 7.40, y1 + 0.13, 0.0)
    wstaw('ceramic_vase_01', kol, (7.66, y0 + 0.30, zb), 0.3, 0.6)
    d = Mebel('Barek_dodatki', kol)
    ML.obrot(d.s(M['ceramika_kremowa'], gladki=True), 7.05, y0 + 0.32, [(0, 0), (0.12, 0), (0.14, 0.04), (0.15, 0.055), (0, 0.02)], n=40, z0=zb)
    for i in range(3):
        d.s(M['terakota'], gladki=True).kula(7.02 + i * 0.045, y0 + 0.31 + (i % 2) * 0.035, zb + 0.05, 0.032, n=16, m=8)
    d.gotowe()
    lampa_wiszaca(kol, 'Lampa_KUDDLAVA', 7.14, (y0 + y1) / 2, 1.52, 'lampion', r=0.295, kabel_od=W.SUFIT['jadalnia'], moc=25)
    plakat(kol, 'Plakat_jadalnia', 'plakat_slonce.png', (W.X['wsch'], 3.30, 1.62), (-1, 0, 0), 0.44, 0.58)


def salon():
    kol = L.kolekcja('M_Salon')
    xf, xb, y0, y1 = SOFA['xf'], SOFA['xb'], SOFA['y0'], SOFA['y1']
    zn, zo = SOFA['nogi'], SOFA['opar']
    ra = 0.16
    meb = Mebel('Sofa', kol)
    nogi = meb.s(M['dab_tonstad'], gladki=True)
    for x in (xf + 0.09, xb - 0.09):
        for y in (y0 + 0.12, y1 - 0.12):
            noga(nogi, x, y, 0.0, zn, r0=0.026, r1=0.017)
            meb.s(M['mosiadz'], gladki=True).cyl(x, y, 0.018, 0.0, 0.025, n=16)
    tap = meb.s(M['sofa'], bevel=0.035, seg=4)
    tap.box(xf + 0.03, xb - 0.03, y0 + 0.03, y1 - 0.03, zn, zn + 0.22)
    ram = meb.s(M['sofa'], bevel=0.075, seg=8)
    ram.box(xf + 0.02, xb, y0, y0 + ra, zn, zn + 0.44)
    ram.box(xf + 0.02, xb, y1 - ra, y1, zn, zn + 0.44)
    zw = meb.s(M['sofa'], gladki=True)
    for yc in (y0 + ra / 2, y1 - ra / 2):
        zw.cyl_os((xf - 0.01, yc, zn + 0.40), (xb - 0.02, yc, zn + 0.40), ra / 2 + 0.02, n=28)
    tap.box(xb - 0.20, xb, y0 + ra - 0.02, y1 - ra + 0.02, zn + 0.20, zo - 0.10)
    pod = meb.s(M['sofa'], bevel=0.05, seg=5)
    zs = zn + 0.22
    szer = (y1 - y0 - 2 * ra) / 2
    for i in range(2):
        ya = y0 + ra + i * szer
        pod.box(xf + 0.01, xb - 0.19, ya + 0.004, ya + szer - 0.004, zs, zs + 0.15)
    opar = meb.s(M['sofa'], bevel=0.08, seg=6)
    for i in range(2):
        ya = y0 + ra + i * szer
        opar.box(xb - 0.38, xb - 0.18, ya + 0.006, ya + szer - 0.006, zs + 0.13, zo)
    meb.gotowe()
    xo = xb - 0.38
    for i, (y, mat, rz) in enumerate(((y0 + ra + 0.26, M['len_rdza'], 0.12), (y0 + ra + 0.74, M['welur_musztarda'], -0.10),
                                      (y1 - ra - 0.28, M['len_oliwka'], 0.10))):
        p = Mebel(f'Poduszka_{i}', kol, loc=(xo - 0.09, y, zs + 0.37), rot=(0, 0.30, rz))
        p.s(mat, bevel=0.07, seg=6).box(-0.07, 0.07, -0.21, 0.21, -0.20, 0.20)
        p.gotowe()
    k = Mebel('Koc', kol)
    k.s(M['len_owies'], bevel=0.01, seg=2).box(xf - 0.01, xb, y1 - ra + 0.01, y1 - 0.01, zn + 0.46, zn + 0.48)
    k.s(M['len_owies'], bevel=0.01, seg=2).box(xf - 0.03, xf - 0.01, y1 - ra + 0.01, y1 - 0.01, zn + 0.10, zn + 0.48)
    k.gotowe()
    tv_y0, tv_y1 = 4.40, 6.20
    lam = Mebel('Lamele_FOGE', kol)
    lam.s(M['filc']).box(W.X['sal0'], W.X['sal0'] + 0.01, tv_y0, tv_y1, 0.0, H)
    y = tv_y0 + 0.008
    sl = lam.s(M['orzech'])
    while y + 0.027 <= tv_y1:
        sl.box(W.X['sal0'] + 0.01, W.X['sal0'] + 0.021, y, y + 0.027, 0.0, H)
        y += 0.04
    lam.gotowe()
    rtv = Mebel('RTV_NIVARO', kol)
    xa, xb2 = W.X['sal0'] + 0.025, W.X['sal0'] + 0.425
    rtv.s(M['orzech'], bevel=0.004, seg=2).box(xa, xb2, tv_y0, tv_y1, 0.20, 0.55)
    for i in range(3):
        ya = tv_y0 + i * (tv_y1 - tv_y0) / 3
        yb = ya + (tv_y1 - tv_y0) / 3
        rtv.s(M['orzech_j'], bevel=0.002, seg=1).box(xb2, xb2 + 0.012, ya + 0.004, yb - 0.004, 0.23, 0.52)
        rtv.s(M['mosiadz'], gladki=True).cyl_os((xb2 + 0.012, (ya + yb) / 2, 0.47), (xb2 + 0.03, (ya + yb) / 2, 0.47), 0.01, n=12)
    for yy in (tv_y0 + 0.10, tv_y1 - 0.10):
        for xx in (xa + 0.07, xb2 - 0.07):
            noga(rtv.s(M['orzech'], gladki=True), xx, yy, 0.0, 0.20, r0=0.02, r1=0.012)
    rtv.gotowe()
    tvc = (tv_y0 + tv_y1) / 2
    tv = Mebel('TV_LG_55C5', kol)
    tw, th = 1.225, 0.704
    tv.s(M['czarny'], bevel=0.003, seg=1).box(W.X['sal0'] + 0.03, W.X['sal0'] + 0.055, tvc - tw / 2, tvc + tw / 2, 1.15 - th / 2, 1.15 + th / 2)
    tv.s(M['ekran']).box(W.X['sal0'] + 0.055, W.X['sal0'] + 0.0565, tvc - tw / 2 + 0.006, tvc + tw / 2 - 0.006, 1.15 - th / 2 + 0.006, 1.15 + th / 2 - 0.006)
    tv.gotowe()
    lampa_stolowa(kol, 'Lampka_RTV', W.X['sal0'] + 0.24, tv_y1 - 0.18, 0.55, 'kula_mosiadz', moc=8)
    wstaw('potted_plant_02', kol, (W.X['sal0'] + 0.22, tv_y0 + 0.22, 0.55), 0.0, 0.55)
    wstaw('decorative_book_set_01', kol, (W.X['sal0'] + 0.24, tv_y0 + 0.62, 0.55), 0.0, 0.85)
    wstaw('ceramic_vase_02', kol, (W.X['sal0'] + 0.24, tvc + 0.35, 0.55), 0.0, 0.7)
    for i, (cx, cy, h) in enumerate(((xf - 0.50, 4.75, 0.53), (xf - 0.42, 5.30, 0.53))):
        st = Mebel(f'Stolik_GLADOM_{i}', kol)
        g = st.s(M['szarozielony'], gladki=True)
        ML.obrot(g, cx, cy, [(0, h - 0.035), (0.225, h - 0.035), (0.225, h), (0.215, h), (0.215, h - 0.03), (0, h - 0.03)], n=48)
        for j in range(4):
            a = math.pi / 4 + j * math.pi / 2
            g.cyl_os((cx + 0.20 * math.cos(a), cy + 0.20 * math.sin(a), 0.0), (cx + 0.17 * math.cos(a), cy + 0.17 * math.sin(a), h - 0.035), 0.008, n=8)
        st.gotowe()
    wstaw('wooden_bowl_01', kol, (xf - 0.50, 4.75, 0.53), 0.0, 0.75)
    wstaw('decorative_book_set_01', kol, (xf - 0.42, 5.30, 0.53), math.pi / 2, 0.6)
    d = Mebel('Dywan_STOCKHOLM', kol)
    d.s(M['dywan_pasy'], bevel=0.004, seg=1).box(5.55, 7.25, 3.81, 6.21, 0.0, 0.010)
    d.gotowe()
    f = Mebel('Fotel_DUCO', kol, loc=(5.85, 6.62, 0), rot=(0, 0, math.radians(40)))
    for x in (-0.25, 0.25):
        for y in (-0.25, 0.25):
            f.s(M['czarne_drewno'], gladki=True).cyl_os((x * 1.12, y * 1.12, 0.0), (x, y, 0.24), 0.016, n=10)
    fw = f.s(M['welur_zielony'], bevel=0.06, seg=5)
    fw.box(-0.315, 0.315, -0.30, 0.33, 0.24, 0.46)
    fw.box(-0.315, 0.315, 0.20, 0.33, 0.44, 0.89)
    fw.box(-0.315, -0.22, -0.20, 0.33, 0.44, 0.62)
    fw.box(0.22, 0.315, -0.20, 0.33, 0.44, 0.62)
    f.gotowe()
    lampa_podlogowa_plisowana(kol, 'Lampa_OKENSAND', 5.47, 6.86, moc=25)
    wstaw('pachira_aquatica_01', kol, (7.70, 6.78, 0.0), 0.8, 0.95)
    zd = doniczka(kol, 'Doniczka_salon', 5.62, 6.20, 0.17, 0.30, nogi=0.16)
    wstaw('calathea_orbifolia_01', kol, (5.62, 6.20, zd), 0.0, 1.0, tylko='calathea_orbifolia_01_a')
    ac = Mebel('Klimatyzator_GREE', kol)
    ac.s(M['agd'], bevel=0.02, seg=4).box(W.X['wsch'] - 0.185, W.X['wsch'], 6.25, 6.954, 2.25, 2.51)
    ac.s(M['grafit']).box(W.X['wsch'] - 0.19, W.X['wsch'] - 0.15, 6.29, 6.91, 2.262, 2.28)
    ac.gotowe()
    zaslona(kol, 'Zaslona_salon_L', 5.70, 6.10, W.Y['pln'] - 0.07)
    zaslona(kol, 'Zaslona_salon_P', 7.58, 7.80, W.Y['pln'] - 0.07)
    ML.box('Szyna_salon', M['grafit'], kol, 5.65, 7.82, W.Y['pln'] - 0.10, W.Y['pln'] - 0.04, H - 0.03, H)
    for i, (y, plik, z) in enumerate(((4.42, 'plakat_matisse_zielony.png', 1.62), (5.01, 'plakat_bauhaus.png', 1.68),
                                      (5.60, 'plakat_matisse_terakota.png', 1.62))):
        plakat(kol, f'Plakat_salon_{i}', plik, (W.X['wsch'], y, z), (-1, 0, 0), 0.50, 0.70)
    pol = Mebel('Polka_MoonTree_FL22', kol)
    pol.s(M['orzech'], bevel=0.003, seg=1).box(W.X['sal0'], W.X['sal0'] + 0.22, 6.22, 7.02, 1.70, 1.738)
    ksiazki(pol, 6.26, 6.62, W.X['sal0'] + 0.01, W.X['sal0'] + 0.20, 1.738, os_='y')
    pol.gotowe()
    wstaw('ceramic_vase_03', kol, (W.X['sal0'] + 0.11, 6.75, 1.738), 0.0, 0.55)
    wstaw('potted_plant_04', kol, (W.X['sal0'] + 0.11, 6.92, 1.738), 0.0, 0.8)
    lampa_wiszaca(kol, 'Lampa_GULLSUDARE', W.SUFIT['salon'][0], W.SUFIT['salon'][1], 1.80, 'lampion', r=0.35, moc=25)


def przedpokoj():
    kol = L.kolekcja('M_Przedpokoj')
    x0, x1, gl, h = LAWKA['x0'], LAWKA['x1'], LAWKA['gl'], LAWKA['h']
    meb = Mebel('Szafa_PAX_przedpokoj', kol)
    kor = meb.s(M['biel_drzwi'])
    fr = meb.s(M['orzech'], bevel=0.0015, seg=1)
    sx0, sx1 = W.X['szacht_hol1'], SZAFA_HOL
    kor.box(sx0, sx1, 0.0, 0.58, 0.0, H)
    fr.box(sx0 + 0.003, sx1 - 0.252, 0.58, 0.598, 0.01, 2.36)
    meb.s(M['stal'], bevel=0.002, seg=1).box(sx1 - 0.248, sx1 - 0.003, 0.58, 0.598, 0.01, 2.36)
    meb.s(M['lustro']).box(sx1 - 0.235, sx1 - 0.016, 0.598, 0.600, 0.03, 2.34)
    fr.box(sx0, sx1, 0.58, 0.598, 2.363, H)
    meb.s(M['mosiadz'], gladki=True).cyl_os((sx1 - 0.30, 0.598, 1.05), (sx1 - 0.30, 0.623, 1.05), 0.012, n=12)
    meb.gotowe()
    y0l, y1l = 0.01, 0.01 + gl
    lw = Mebel('Lawka_RBS27', kol)
    dr = lw.s(M['orzech'], bevel=0.003, seg=1)
    n = 0.035
    for xs in (x0, x1 - n):
        for ys in (y0l, y1l - n):
            dr.box(xs, xs + n, ys, ys + n, 0.0, h - 0.045)
        for z in (0.06, 0.22):
            dr.box(xs, xs + n, y0l + n, y1l - n, z, z + 0.03)
    for ys in (y0l, y1l - n):
        dr.box(x0 + n, x1 - n, ys, ys + 0.02, h - 0.10, h - 0.045)
    dr.box(x0, x1, y0l, y1l, h - 0.06, h - 0.045)
    rur = lw.s(M['chrom'], gladki=True)
    for z in (0.075, 0.235):
        for k in range(4):
            y = y0l + n + 0.03 + k * (gl - 2 * n - 0.06) / 3
            rur.cyl_os((x0 + n, y, z + 0.022), (x1 - n, y, z + 0.022), 0.008, n=12)
    lw.s(M['len_owies'], bevel=0.018, seg=3).box(x0 + 0.004, x1 - 0.004, y0l + 0.004, y1l - 0.004, h - 0.045, h)
    lw.gotowe()
    wz, ws, wd = WIESZAK['z'], WIESZAK['szer'], WIESZAK['gl']
    xa = (x0 + x1) / 2 - ws / 2
    xb = xa + ws
    wk = Mebel('Wieszak_W2', kol)
    pl = wk.s(M['orzech'], bevel=0.002, seg=1)
    pl.box(xa, xb, 0.0, 0.018, wz, wz + WIESZAK['wys'])
    pl.box(xa, xb, 0.0, wd, wz + WIESZAK['wys'], wz + WIESZAK['wys'] + 0.018)
    zl = wk.s(M['mosiadz'], gladki=True)
    for i in range(4):
        xh = xa + 0.09 + i * (ws - 0.18) / 3
        zl.cyl_os((xh, 0.018, wz + 0.10), (xh, 0.07, wz + 0.10), 0.006, n=10)
        zl.cyl_os((xh, 0.07, wz + 0.10), (xh, 0.075, wz + 0.14), 0.006, n=10)
        zl.kula(xh, 0.075, wz + 0.145, 0.009, n=12, m=6)
    wk.s(M['len_rdza'], bevel=0.02, seg=3).box(xa + 0.04, xa + 0.16, 0.03, 0.13, wz + 0.10 - 0.70, wz + 0.10)
    wk.s(M['len_oliwka'], bevel=0.02, seg=3).box(xb - 0.16, xb - 0.04, 0.03, 0.13, wz + 0.10 - 0.60, wz + 0.10)
    wk.gotowe()
    wstaw('wicker_basket_01', kol, ((xa + xb) / 2 - 0.10, 0.10, wz + WIESZAK['wys'] + 0.018), 0.0, 0.8)
    wstaw('ceramic_vase_03', kol, (xb - 0.08, 0.10, wz + WIESZAK['wys'] + 0.018), 0.0, 0.4)
    sb = Mebel('Szafka_buty_STALL', kol)
    sb.s(M['dab'], bevel=0.003, seg=1).box(W.X['hol0'], W.X['hol0'] + 0.17, 2.08, 3.04, 0.0, 0.90)
    for i in range(4):
        ya = 2.08 + i * 0.24
        sb.s(M['dab'], bevel=0.002, seg=1).box(W.X['hol0'] + 0.17, W.X['hol0'] + 0.178, ya + 0.003, ya + 0.237, 0.02, 0.88)
        sb.s(M['mosiadz']).box(W.X['hol0'] + 0.178, W.X['hol0'] + 0.19, ya + 0.08, ya + 0.16, 0.84, 0.855)
    sb.gotowe()
    wstaw('potted_plant_04', kol, (W.X['hol0'] + 0.09, 2.30, 0.90), 0.0, 0.9)
    wstaw('ceramic_vase_04', kol, (W.X['hol0'] + 0.09, 2.95, 0.90), 0.0, 0.55)
    lu = Mebel('Lustro_Ida', kol, loc=(W.X['hol0'], 2.62, 1.48), rot=(0, math.pi / 2, 0))
    ML.obrot(lu.s(M['mosiadz'], gladki=True), 0, 0, [(0.0, 0.0), (0.275, 0.0), (0.275, 0.03), (0.0, 0.03)], n=64)
    ML.obrot(lu.s(M['lustro'], gladki=True), 0, 0, [(0.0, 0.029), (0.26, 0.029), (0.26, 0.031), (0.0, 0.031)], n=64)
    lu.gotowe()
    lampa_wiszaca(kol, 'Lampa_przedpokoj', W.SUFIT['przedpokoj'][0], W.SUFIT['przedpokoj'][1], 2.00, 'kula', r=0.145, moc=30)
    plakat(kol, 'Plakat_przedpokoj', 'plakat_twarz.png', (W.X['hol0'], 0.90, 1.55), (1, 0, 0), 0.30, 0.40)


def sypialnia():
    kol = L.kolekcja('M_Sypialnia')
    x0, x1, y0, y1 = 0.02, 2.09, 4.51, 6.22
    meb = Mebel('Lozko_IDANAS', kol)
    cb = meb.s(M['ciemny_braz'], bevel=0.02, seg=4)
    cb.box(x0, x0 + 0.06, y0, y1, 0.0, 1.12)
    cb.box(x1 - 0.05, x1, y0, y1, 0.0, 0.42)
    meb.s(M['ciemny_braz'], bevel=0.006, seg=2).box(x0 + 0.06, x1 - 0.05, y0, y0 + 0.03, 0.12, 0.34)
    meb.s(M['ciemny_braz'], bevel=0.006, seg=2).box(x0 + 0.06, x1 - 0.05, y1 - 0.03, y1, 0.12, 0.34)
    meb.s(M['materac'], bevel=0.04, seg=3).box(x0 + 0.07, x1 - 0.06, y0 + 0.035, y1 - 0.035, 0.30, 0.54)
    meb.s(M['len_bialy'], bevel=0.05, seg=4).box(x0 + 0.62, x1 - 0.05, y0 + 0.02, y1 - 0.02, 0.50, 0.60)
    meb.s(M['len_oliwka'], bevel=0.03, seg=3).box(x1 - 0.58, x1 - 0.06, y0 + 0.0, y1 - 0.0, 0.58, 0.625)
    pod = meb.s(M['len_bialy'], bevel=0.07, seg=5)
    pod.box(x0 + 0.10, x0 + 0.28, y0 + 0.10, y0 + 0.80, 0.54, 0.80)
    pod.box(x0 + 0.10, x0 + 0.28, y1 - 0.80, y1 - 0.10, 0.54, 0.80)
    meb.s(M['len_rdza'], bevel=0.06, seg=5).box(x0 + 0.28, x0 + 0.40, y0 + 0.55, y0 + 0.95, 0.56, 0.82)
    meb.s(M['welur_musztarda'], bevel=0.05, seg=5).box(x0 + 0.29, x0 + 0.40, y1 - 0.95, y1 - 0.62, 0.56, 0.78)
    meb.gotowe()
    for i, (ya, yb) in enumerate(((4.08, 4.47), (6.26, 6.65))):
        sn = Mebel(f'Stolik_nocny_{i}', kol)
        sn.s(M['orzech'], bevel=0.004, seg=2).box(0.02, 0.41, ya, yb, 0.20, 0.55)
        sn.s(M['orzech_j'], bevel=0.002, seg=1).box(0.41, 0.422, ya + 0.01, yb - 0.01, 0.38, 0.53)
        sn.s(M['mosiadz'], gladki=True).cyl_os((0.422, (ya + yb) / 2, 0.455), (0.44, (ya + yb) / 2, 0.455), 0.009, n=12)
        for x in (0.07, 0.36):
            for y in (ya + 0.05, yb - 0.05):
                dx = -0.03 if x < 0.2 else 0.03
                dy = -0.03 if y < (ya + yb) / 2 else 0.03
                sn.s(M['orzech'], gladki=True).cyl_os((x + dx, y + dy, 0.0), (x, y, 0.20), 0.013, n=10)
        sn.gotowe()
        lampa_stolowa(kol, f'Lampka_AKTERSPRING_{i}', 0.20, (ya + yb) / 2, 0.55, 'kula_mosiadz', moc=7)
    wstaw('decorative_book_set_01', kol, (0.30, 6.36, 0.55), 0.0, 0.6)
    wstaw('anthurium_botany_01', kol, (0.30, 4.20, 0.55), 0.0, 0.5, tylko='anthurium_botany_01_a')
    sz = Mebel('Szafa_PAX_MEHAMN', kol)
    yS = W.Y['syp0']
    sz.s(M['biel_drzwi']).box(0.0, 2.00, yS, yS + 0.58, 0.0, H)
    for (xa, xb, yy) in ((0.005, 1.01, yS + 0.60), (0.99, 1.995, yS + 0.635)):
        sz.s(M['czarny'], bevel=0.002, seg=1).box(xa, xb, yy, yy + 0.022, 0.02, 2.35)
        sz.s(M['orzech'], bevel=0.001, seg=1).box(xa + 0.025, xb - 0.025, yy + 0.022, yy + 0.024, 0.045, 2.325)
        sz.s(M['czarny']).box(xa + 0.025, xb - 0.025, yy + 0.022, yy + 0.026, 1.17, 1.19)
    sz.s(M['czarny']).box(0.0, 2.00, yS + 0.58, yS + 0.66, 2.35, 2.40)
    sz.s(M['biel_drzwi']).box(0.0, 2.00, yS + 0.58, yS + 0.66, 2.40, H)
    sz.gotowe()
    dy = Mebel('Dywan_JARNVAG', kol)
    dy.s(M['welna'], bevel=0.006, seg=1).box(0.95, 2.55, 4.20, 6.50, 0.0, 0.012)
    dy.gotowe()
    zaslona(kol, 'Zaslona_syp_L', 1.35, 1.66, W.Y['pln'] - 0.07)
    zaslona(kol, 'Zaslona_syp_P', 2.58, 2.92, W.Y['pln'] - 0.07)
    ML.box('Szyna_syp', M['grafit'], kol, 1.30, 2.97, W.Y['pln'] - 0.10, W.Y['pln'] - 0.04, H - 0.03, H)
    pol = Mebel('Polka_LACK_sypialnia', kol)
    pol.s(M['orzech'], bevel=0.003, seg=1).box(0.0, 0.26, 4.81, 5.91, 1.30, 1.35)
    pj = Mebel('Projektor', kol)
    pj.s(M['grafit'], bevel=0.02, seg=4).box(0.10, 0.21, 5.325, 5.435, 1.35, 1.52)
    pj.s(M['stal'], bevel=0.01, seg=2).box(0.10, 0.21, 5.325, 5.435, 1.47, 1.52)
    pj.s(M['czarne_szklo'], gladki=True).cyl_os((0.21, 5.38, 1.495), (0.214, 5.38, 1.495), 0.017, n=24)
    pj.gotowe()
    ksiazki(pol, 4.85, 5.22, 0.01, 0.22, 1.35, os_='y', hmin=0.15, hmax=0.22)
    pol.gotowe()
    wstaw('ceramic_vase_03', kol, (0.12, 5.75, 1.35), 0.0, 0.45)
    wstaw('potted_plant_01', kol, (2.82, 6.72, 0.0), 1.2, 1.0)
    lampa_wiszaca(kol, 'Lampa_MUDDERVERK_syp', W.SUFIT['sypialnia'][0], W.SUFIT['sypialnia'][1], 2.02, 'kula', r=0.145, moc=30)


def biuro():
    kol = L.kolekcja('M_Biuro')

    def biurko(nazwa, x0, x1, y0, y1):
        b = Mebel(nazwa, kol)
        b.s(M['dab_biurko'], bevel=0.003, seg=1).box(x0, x1, y0, y1, 0.72, 0.745)
        cz = b.s(M['czarny'])
        if x1 - x0 > y1 - y0:
            for x in (x0 + 0.08, x1 - 0.08):
                cz.box(x - 0.03, x + 0.03, y0 + 0.06, y1 - 0.06, 0.0, 0.025)
                cz.box(x - 0.035, x + 0.035, (y0 + y1) / 2 - 0.035, (y0 + y1) / 2 + 0.035, 0.025, 0.69)
            cz.box(x0 + 0.06, x1 - 0.06, y0 + 0.10, y1 - 0.10, 0.69, 0.72)
        else:
            for y in (y0 + 0.08, y1 - 0.08):
                cz.box(x0 + 0.06, x1 - 0.06, y - 0.03, y + 0.03, 0.0, 0.025)
                cz.box((x0 + x1) / 2 - 0.035, (x0 + x1) / 2 + 0.035, y - 0.035, y + 0.035, 0.025, 0.69)
            cz.box(x0 + 0.10, x1 - 0.10, y0 + 0.06, y1 - 0.06, 0.69, 0.72)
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

    for i, (ya, yb) in enumerate(BIURKA):
        biurko(f'Biurko_{i + 1}', 3.30, 4.00, ya, yb)
        yc = (ya + yb) / 2
        monitor(f'Monitor_{i + 1}', 3.50, yc, math.pi / 2)
        krzeslo_biurowe(f'Krzeslo_biuro_{i + 1}', 4.32, yc + (0.05 if i else -0.05), -math.pi / 2 + (0.12 if i else -0.12))
    lampa_stolowa(kol, 'Lampka_RODFLIK_1', 3.40, BIURKA[0][0] + 0.12, 0.745, 'biurkowa', moc=6, rot=math.radians(35))
    lampa_stolowa(kol, 'Lampka_RODFLIK_2', 3.40, BIURKA[1][1] - 0.12, 0.745, 'biurkowa', moc=6, rot=math.radians(-35))
    zd = doniczka(kol, 'Doniczka_biuro', 4.72, 6.62, 0.14, 0.26, mat='terakota', nogi=0.14)
    wstaw('calathea_orbifolia_01', kol, (4.72, 6.62, zd), 0.0, 1.0, tylko='calathea_orbifolia_01_b')
    rg = Mebel('Regal_BILLY', kol)
    rx0, rx1, ry0, ry1 = 3.30, 4.10, W.Y['biu0'], W.Y['biu0'] + 0.28
    w = rg.s(M['orzech'], bevel=0.002, seg=1)
    w.box(rx0, rx0 + 0.018, ry0, ry1, 0.0, 2.02)
    w.box(rx1 - 0.018, rx1, ry0, ry1, 0.0, 2.02)
    w.box(rx0, rx1, ry0, ry0 + 0.005, 0.0, 2.02)
    for z in (0.0, 0.40, 0.78, 1.16, 1.54, 2.00):
        w.box(rx0, rx1, ry0, ry1, z + (0.06 if z == 0.0 else 0.0), z + 0.02 + (0.06 if z == 0.0 else 0.0))
    w.box(rx0 + 0.018, rx1 - 0.018, ry1 - 0.02, ry1, 0.0, 0.06)
    for i, z in enumerate((0.08, 0.42, 0.80, 1.18, 1.56)):
        if i == 2:
            ksiazki(rg, rx0 + 0.03, rx0 + 0.42, ry0 + 0.02, ry1 - 0.02, z, hmin=0.20, hmax=0.30)
        else:
            ksiazki(rg, rx0 + 0.03, rx1 - 0.03, ry0 + 0.02, ry1 - 0.02, z, hmin=0.20, hmax=0.30, przerwa=0.12)
    rg.gotowe()
    wstaw('brass_vase_02', kol, (3.90, ry0 + 0.14, 0.80), 0.0, 0.5)
    wstaw('potted_plant_02', kol, (3.70, ry0 + 0.14, 2.02), 0.0, 0.8)
    sw = Mebel('Szafa_PAX_FORSAND_wneka', kol)
    xa, xb = W.X['wneka0'], W.X['biu1']
    yt = W.Y['biu0'] - 0.02
    sw.s(M['biel_drzwi']).box(xa, xa + 0.75, W.Y['wneka0'], yt, 0.0, H)
    sw.s(M['biel_drzwi']).box(xa + 0.75, xb, W.Y['wneka0'], yt - 0.56, 0.0, H)
    sw.s(M['biel_drzwi']).box(xa + 0.75, xb, yt - 0.56, W.Y['biu0'], 2.36, H)
    f = sw.s(M['biel_drzwi'], bevel=0.0015, seg=1)
    f.box(xa + 0.003, xa + 0.498, yt, W.Y['biu0'], 0.01, 2.36)
    f.box(xa + 0.502, xa + 0.747, yt, W.Y['biu0'], 0.01, 2.36)
    for zp in (0.0, 0.40, 0.80, 1.20, 1.60, 2.00, 2.34):
        sw.s(M['biel_drzwi']).box(xa + 0.75, xb, yt - 0.56, W.Y['biu0'], zp, zp + 0.018)
    sw.s(M['biel_drzwi']).box(xb - 0.018, xb, yt - 0.56, W.Y['biu0'], 0.0, 2.36)
    sw.s(M['kompozyt_ciemny']).box(xa + 0.752, xb - 0.018, yt - 0.56, yt - 0.55, 0.0, 2.36)
    f.box(xa, xb, yt, W.Y['biu0'], 2.363, H)
    sh = sw.s(M['kompozyt_ciemny'])
    for x in (xa + 0.498,):
        sh.box(x, x + 0.002, yt + 0.019, W.Y['biu0'] + 0.0005, 0.01, 2.36)
    for x in (xa + 0.45, xa + 0.55):
        sw.s(M['mosiadz']).cyl_os((x, W.Y['biu0'], 1.05), (x, W.Y['biu0'] + 0.025, 1.05), 0.012, n=12)
    sw.gotowe()
    pl = Mebel('Polki_biuro', kol)
    for z in (1.78, 2.10):
        pl.s(M['orzech'], bevel=0.003, seg=1).box(W.X['biu0'], W.X['biu0'] + 0.26, 4.45, 5.55, z, z + 0.05)
        ksiazki(pl, 4.50, 4.95, W.X['biu0'] + 0.01, W.X['biu0'] + 0.20, z + 0.05, os_='y', hmin=0.15, hmax=0.24)
    pl.gotowe()
    wstaw('ceramic_vase_04', kol, (W.X['biu0'] + 0.11, 5.30, 1.83), 0.0, 0.5)
    plakat(kol, 'Plakat_biuro_1', 'plakat_linie.png', (W.X['biu1'], 5.70, 1.50), (-1, 0, 0), 0.70, 0.52)
    plakat(kol, 'Plakat_biuro_2', 'plakat_matisse_granat.png', (W.X['biu1'], 4.95, 1.50), (-1, 0, 0), 0.40, 0.53)
    ro = Mebel('Roleta_biuro', kol)
    ro.s(M['zaslona']).box(3.26, 4.12, W.Y['pln'] + 0.02, W.Y['pln'] + 0.025, 1.45, 2.18)
    ro.s(M['grafit']).cyl_os((3.26, W.Y['pln'] + 0.03, 2.20), (4.12, W.Y['pln'] + 0.03, 2.20), 0.02, n=12)
    ro.gotowe()
    dy = Mebel('Dywan_STROG_biuro', kol)
    dy.s(M['juta'], bevel=0.005, seg=1).box(3.90, 5.10, 4.70, 6.50, 0.0, 0.008)
    dy.gotowe()
    lampa_wiszaca(kol, 'Lampa_MUDDERVERK_biuro', W.SUFIT['biuro'][0], W.SUFIT['biuro'][1], 2.02, 'kula', r=0.145, moc=30)


def lazienka():
    kol = L.kolekcja('M_Lazienka')
    x0, x1 = W.X['laz0'], W.X['laz1']
    yp = 2.20
    t = 0.01
    p = Mebel('Plytki_lazienka', kol)
    tr_x, tr_y = p.s(M['trawertyn_x']), p.s(M['trawertyn_y'])
    tr_y.box(x0, x0 + t, 0.0, W.Y['laz1'], 0.0, H)
    tr_x.box(x0, x1, W.Y['laz1'] - t, W.Y['laz1'], 0.0, H)
    tr_y.box(x1 - t, x1, yp, W.Y['laz1'], 0.0, H)
    tr_y.box(x1 - t, x1, 2.06, yp, 0.0, H)
    tr_y.box(x1 - t, x1, 0.0, 1.15, 0.0, H)
    tr_y.box(x1 - t, x1, 1.15, 2.06, 2.05, H)
    tr_x.box(x0, x1, 0.0, t, 0.0, H)
    p.gotowe()
    pr = Mebel('Pralka_suszarka_slupek' if LAZ == 'A' else 'Pralka', kol)
    a, b = 0.215, 0.815
    c = (a + b) / 2
    for z0 in ((0.0, 0.88) if LAZ == 'A' else (0.0,)):
        pr.s(M['agd'], bevel=0.008, seg=2).box(a, b, 0.03, 0.60, z0, z0 + 0.85)
        pr.s(M['chrom'], gladki=True).cyl_os((c, 0.60, z0 + 0.42), (c, 0.625, z0 + 0.42), 0.20, n=40)
        pr.s(M['czarne_szklo'], gladki=True).cyl_os((c, 0.62, z0 + 0.42), (c, 0.628, z0 + 0.42), 0.16, n=40)
        pr.s(M['grafit']).box(a + 0.02, b - 0.02, 0.599, 0.602, z0 + 0.74, z0 + 0.82)
    if LAZ == 'A':
        pr.s(M['stal'], bevel=0.003, seg=1).box(a, b, 0.03, 0.60, 0.85, 0.88)
        pr.s(M['stal'], bevel=0.002, seg=1).box(a + 0.08, b - 0.08, 0.60, 0.64, 0.855, 0.875)
        pr.s(M['orzech'], bevel=0.003, seg=1).box(x0 + t, 0.83, 0.0, 0.30, 1.98, 2.01)
    pr.gotowe()
    if LAZ == 'A':
        wstaw('wicker_basket_01', kol, (0.40, 0.15, 2.01), 0.0, 1.1)
        wstaw('potted_plant_04', kol, (0.70, 0.15, 2.01), 0.0, 0.8)
    else:
        wstaw('wicker_basket_01', kol, (0.42, 0.25, 0.85), 0.0, 1.0)
        wstaw('potted_plant_04', kol, (0.70, 0.20, 0.85), 0.0, 0.7)
    kosz = Mebel('Kosz_BRANAS', kol)
    kosz.s(M['rattan'], bevel=0.02, seg=3).box(0.88, 1.28, 0.03, 0.43, 0.0, 0.60)
    kosz.s(M['rattan'], bevel=0.01, seg=2).box(0.87, 1.29, 0.02, 0.44, 0.60, 0.63)
    kosz.gotowe()
    rc = Mebel('Recznik_drabinka', kol)
    dx = 0.0 if LAZ == 'A' else -0.50
    rc.s(M['len_owies'], bevel=0.01, seg=2).box(0.98 + dx, 1.32 + dx, 0.07, 0.11, 1.55, 2.05)
    rc.s(M['len_owies'], bevel=0.01, seg=2).box(0.98 + dx, 1.32 + dx, 0.04, 0.11, 2.03, 2.07)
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
    dy = Mebel('Dywanik_TOFTBO', kol)
    dy.s(M['len_owies'], bevel=0.015, seg=2).box(0.80, 1.30, 1.25, 2.05, 0.0, 0.012)
    dy.gotowe()
    lx, ly = W.SUFIT['lazienka']
    pf = Mebel('Plafon_Ronda_IP44', kol)
    ML.obrot(pf.s(M['mosiadz'], gladki=True), lx, ly, [(0.0, 0.0), (0.095, 0.0), (0.09, 0.02), (0.05, 0.04), (0.05, 0.075), (0.0, 0.075)], n=48, z0=H - 0.075)
    pf.s(M['opal'], gladki=True).kula(lx, ly, H - 0.155, 0.08, n=32, m=16, sz=1.15)
    pf.gotowe()
    ML.swiatlo_punkt('Plafon_Ronda_IP44_L', kol, (lx, ly, H - 0.27), 75, CIEPLE, r=0.05)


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
    kam('R_salon_od_balkonu', (6.60, 6.95, 1.35), (6.20, 2.20, 1.05), lens=18)
    kam('R_kuchnia', (5.42, 3.05, 1.60), (7.30, 0.75, 1.10), lens=16)
    kam('R_jadalnia', (5.45, 5.20, 1.40), (7.60, 2.60, 0.85), lens=18)
    kam('R_sypialnia', (2.95, 4.40, 1.55), (0.30, 5.70, 0.85), lens=16)
    kam('R_sypialnia_szafa', (0.55, 6.85, 1.55), (1.80, 3.40, 0.95), lens=16)
    kam('R_biuro', (5.05, 3.90, 1.60), (3.60, 6.50, 0.90), lens=16)
    kam('R_lazienka', (1.78, 0.80, 1.65), (0.35, 2.65, 1.00), lens=14)
    kam('R_lazienka_pralka', (1.05, 2.95, 1.70), (1.10, 0.05, 0.75), lens=14)
    kam('R_przedpokoj', (5.15, 1.95, 1.55), (2.70, 0.40, 1.00), lens=15)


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
