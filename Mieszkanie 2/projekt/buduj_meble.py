import sys
import os
import math
import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
from mathutils import Vector, Matrix
import wymiary as W
import bl_lib as L
import meble_lib as ML

TU = os.path.dirname(os.path.abspath(__file__))
WEJSCIE = os.path.join(TU, 'mieszkanie2.blend')
PLIK = os.path.join(TU, 'mieszkanie2_meble.blend')
ASSETS = os.path.join(TU, 'assets')
H = W.H
M = {}
CIEPLE = (1.0, 0.80, 0.60)

Z_COK, Z_BLAT, GR = 0.08, 0.88, 0.028
ZB = Z_BLAT + GR
Z_G0, Z_G1 = 1.45, 2.25
KX = 2.63
SOFA = dict(xf=2.12, xb=3.05, y0=3.75, y1=6.00)
LOZKO = dict(x0=-2.96, x1=-0.90, y0=4.55, y1=6.21, szczyt=1.11)
STOL = dict(x0=1.00, x1=1.84, y0=1.85, y1=2.59)


def panele(nazwa):
    m = ML.tex(nazwa, 'white_oak_veneer', 'white_oak_veneer_diff_2k.jpg', 0.9, rough_img='white_oak_veneer_rough_2k.jpg',
               nor_img='white_oak_veneer_nor_gl_2k.jpg', nor_moc=0.15, tint=(0.80, 0.66, 0.50), os2d=('Y', 'X'), coat=0.05, szary=True)
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    zrodlo = b.inputs['Base Color'].links[0].from_socket
    nor = b.inputs['Normal'].links[0].from_socket
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    com = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    nt.links.new(sep.outputs['Y'], com.inputs['X'])
    nt.links.new(sep.outputs['X'], com.inputs['Y'])
    br = nt.nodes.new('ShaderNodeTexBrick')
    br.offset = 0.37
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = 1.285
    br.inputs['Row Height'].default_value = 0.28
    br.inputs['Mortar Size'].default_value = 0.0012
    br.inputs['Mortar Smooth'].default_value = 0.4
    br.inputs['Bias'].default_value = 0.0
    br.inputs['Color1'].default_value = (0.88, 0.87, 0.85, 1)
    br.inputs['Color2'].default_value = (1.05, 1.03, 1.0, 1)
    br.inputs['Mortar'].default_value = (0.42, 0.38, 0.33, 1)
    nt.links.new(com.outputs['Vector'], br.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    mx.blend_type = 'MULTIPLY'
    mx.inputs['Factor'].default_value = 1.0
    nt.links.new(zrodlo, mx.inputs['A'])
    nt.links.new(br.outputs['Color'], mx.inputs['B'])
    nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.3
    bump.inputs['Distance'].default_value = 0.001
    inv = nt.nodes.new('ShaderNodeMath')
    inv.operation = 'SUBTRACT'
    inv.inputs[0].default_value = 1.0
    nt.links.new(br.outputs['Fac'], inv.inputs[1])
    nt.links.new(inv.outputs[0], bump.inputs['Height'])
    nt.links.new(nor, bump.inputs['Normal'])
    nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def materialy():
    M['sciana'] = ML.pbr('M_sciana', (0.86, 0.85, 0.82), rough=0.92)
    M['sufit'] = ML.pbr('M_sufit', (0.88, 0.88, 0.87), rough=0.95)
    M['panele'] = panele('M_panele')
    M['gres'] = ML.zellige('M_gres_laz', ('X', 'Y'), (0.66, 0.66, 0.64), (0.69, 0.69, 0.67), fuga=(0.52, 0.52, 0.50),
                           szer=0.60, wys=0.60, szum=0.12, rough=0.45, coat=0.0)
    kafel = dict(fuga=(0.74, 0.74, 0.72), szer=0.60, wys=0.30, szum=0.05, rough=0.3, coat=0.15)
    M['glazura_x'] = ML.zellige('M_glazura_x', ('Y', 'Z'), (0.89, 0.89, 0.88), (0.91, 0.91, 0.90), **kafel)
    M['glazura_y'] = ML.zellige('M_glazura_y', ('X', 'Z'), (0.89, 0.89, 0.88), (0.91, 0.91, 0.90), **kafel)
    dab = dict(rough_img='white_oak_veneer_rough_2k.jpg', nor_img='white_oak_veneer_nor_gl_2k.jpg', nor_moc=0.2)
    M['blat'] = ML.tex('M_blat_dab', 'white_oak_veneer', 'white_oak_veneer_diff_2k.jpg', 0.8, tint=(0.95, 0.83, 0.66), coat=0.1, **dab)
    M['front'] = ML.pbr('M_front_bialy', (0.86, 0.86, 0.85), rough=0.45)
    M['korpus'] = ML.pbr('M_korpus_bialy', (0.80, 0.80, 0.79), rough=0.6)
    M['cien'] = ML.pbr('M_wnetrze_polki', (0.52, 0.52, 0.51), rough=0.7)
    M['czarny'] = ML.pbr('M_czarny_mat', (0.02, 0.02, 0.02), rough=0.45)
    M['grafit'] = ML.pbr('M_grafit', (0.10, 0.10, 0.11), rough=0.45)
    M['stal'] = ML.pbr('M_stal', (0.75, 0.74, 0.72), rough=0.3, metal=1.0)
    M['chrom'] = ML.pbr('M_chrom', (0.92, 0.92, 0.92), rough=0.08, metal=1.0)
    M['szklo_cien'] = ML.pbr('M_szklo_parawan', (0.90, 0.96, 0.95), rough=0.0, alpha=0.12)
    M['lustro'] = ML.pbr('M_lustro', (0.95, 0.95, 0.95), rough=0.0, metal=1.0)
    M['ekran'] = ML.pbr('M_ekran', (0.004, 0.004, 0.005), rough=0.05, coat=1.0)
    M['ceramika'] = ML.pbr('M_ceramika', (0.88, 0.87, 0.85), rough=0.08, coat=0.8)
    M['ceramika_wn'] = ML.pbr('M_ceramika_wnetrze', (0.80, 0.80, 0.79), rough=0.12, coat=0.6)
    M['agd'] = ML.pbr('M_agd_biale', (0.84, 0.84, 0.83), rough=0.25, coat=0.4)
    M['czarne_szklo'] = ML.pbr('M_czarne_szklo', (0.008, 0.008, 0.009), rough=0.04, coat=1.0)
    M['biel_drzwi'] = ML.pbr('M_drzwi_biale', (0.84, 0.83, 0.81), rough=0.35)
    M['opal'] = ML.pbr('M_szklo_opal', (0.95, 0.93, 0.90), rough=0.3, emis=1.5, emis_kolor=CIEPLE)
    M['led'] = ML.pbr('M_led', (1.0, 0.85, 0.7), emis=8.0, emis_kolor=CIEPLE)
    M['materac'] = ML.pbr('M_materac', (0.86, 0.85, 0.82), rough=0.9)
    lin = dict(nor_img='rough_linen_nor_gl_2k.jpg', nor_moc=0.8, rough=0.9, sheen=0.4, szary=True)
    M['sofa'] = ML.tex('M_sofa_szara', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.12, tint=(0.46, 0.46, 0.46),
                       nor_img='rough_linen_nor_gl_2k.jpg', nor_moc=1.2, rough=0.95, sheen=0.5, szary=True)
    M['len_bialy'] = ML.tex('M_len_bialy', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.86, 0.85, 0.82), **lin)
    M['len_szary'] = ML.tex('M_len_szary', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.58, 0.58, 0.57), **lin)
    M['len_krem'] = ML.tex('M_len_krem', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.80, 0.74, 0.63), **lin)
    M['zaslona'] = ML.tex('M_zaslona', 'rough_linen', 'rough_linen_diff_2k.jpg', 0.3, tint=(0.90, 0.89, 0.87), **lin)
    M['zaslona'].node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 0.2
    M['dywan'] = ML.tex('M_dywan', 'poly_wool_herringbone', 'poly_wool_herringbone_diff_2k.jpg', 0.4,
                        nor_img='poly_wool_herringbone_nor_gl_2k.jpg', nor_moc=0.8, tint=(0.68, 0.64, 0.58), rough=0.95, szary=True)
    M['filc'] = ML.pbr('M_filc_czarny', (0.02, 0.02, 0.02), rough=1.0)
    M['trawa'] = ML.pbr('M_trawa', (0.10, 0.18, 0.06), rough=1.0)
    M['beton'] = ML.pbr('M_beton', (0.45, 0.44, 0.42), rough=0.9)
    M['drzwi_wej'] = ML.pbr('M_drzwi_wejsciowe', (0.13, 0.13, 0.14), rough=0.4)


class Mebel:
    def __init__(self, nazwa, kol, loc=(0, 0, 0), rot=(0, 0, 0)):
        self.nazwa, self.kol, self.loc, self.rot = nazwa, kol, loc, rot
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
        for i, (k, (s, mat)) in enumerate(self.cz.items()):
            ob = ML.obiekt(s, f'{self.nazwa}_{i}', mat, self.kol, bevel=k[1], seg=k[2], gladki=k[3])
            if ob:
                ob.parent = em
        return em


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
        n.parent = em
        n.matrix_parent_inverse = Matrix.Identity(4)
        n.matrix_basis = Matrix.Translation(-c) @ o.matrix_world
    return em


def lampa_skurup(kol, nazwa, x, y, z_dol, kabel_od=None, moc=35.0):
    meb = Mebel(nazwa, kol)
    r = 0.19
    ML.obrot(meb.s(M['czarny'], gladki=True), x, y, [(r, 0.0), (r * 0.98, 0.06), (r * 0.80, 0.18), (0.05, 0.29), (0.0, 0.29)], n=48, z0=z_dol)
    ML.obrot(meb.s(M['czarny'], gladki=True), x, y, [(0.0, 0.287), (0.05, 0.287), (r * 0.80 - 0.004, 0.18), (r * 0.98 - 0.004, 0.06), (r - 0.004, 0.0)], n=48, z0=z_dol)
    meb.s(M['opal'], gladki=True).kula(x, y, z_dol + 0.12, 0.055, n=24, m=12)
    s = meb.s(M['czarny'])
    zt = z_dol + 0.29
    if kabel_od:
        kx, ky = kabel_od
        s.cyl_os((x, y, zt), (x, y, H - 0.01), 0.003, n=6)
        s.cyl_os((x, y, H - 0.01), (kx, ky, H - 0.01), 0.003, n=6)
        s.cyl(x, y, 0.012, H - 0.03, H, n=16)
        s.cyl(kx, ky, 0.05, H - 0.02, H, n=24)
    else:
        s.cyl_os((x, y, zt), (x, y, H), 0.003, n=6)
        s.cyl(x, y, 0.05, H - 0.02, H, n=24)
    meb.gotowe()
    ML.swiatlo_punkt(nazwa + '_L', kol, (x, y, z_dol + 0.10), moc, CIEPLE, r=0.05)


def plafon(kol, nazwa, x, y, r, h, moc=25.0):
    meb = Mebel(nazwa, kol)
    ML.obrot(meb.s(M['opal'], gladki=True), x, y, [(0.0, 0.0), (r * 0.70, 0.0), (r * 0.95, h * 0.35), (r, h * 0.8), (r, h), (0.0, h)], n=48, z0=H - h)
    meb.gotowe()
    ML.swiatlo_punkt(nazwa + '_L', kol, (x, y, H - h - 0.06), moc, CIEPLE, r=r * 0.6)


def zaslona(kol, nazwa, x0, x1, y, falda=0.07, z0=0.02, z1=H - 0.13):
    s = L.Siatka()
    n = max(6, int((x1 - x0) / 0.045))
    pd, pg = [], []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        dy = falda * 0.5 * math.sin(t * n * math.pi)
        pd.append((x, y + dy, z0))
        pg.append((x, y + dy, z1))
    for i in range(n):
        s.quad([pd[i], pd[i + 1], pg[i + 1], pg[i]])
    ob = s.obiekt(nazwa, M['zaslona'], kol, gladki=True)
    md = ob.modifiers.new('Grubosc', 'SOLIDIFY')
    md.thickness = 0.004
    return ob


def karnisz(kol, nazwa, x0, x1, y, z):
    meb = Mebel(nazwa, kol)
    s = meb.s(M['czarny'], gladki=True)
    s.cyl_os((x0, y, z), (x1, y, z), 0.0095, n=16)
    for xx in (x0 + 0.10, x1 - 0.10):
        s.cyl_os((xx, y, z), (xx, W.Y['pln'], z), 0.007, n=10)
    meb.s(M['czarny'], gladki=True).kula(x0, y, z, 0.016, n=16, m=8)
    meb.s(M['czarny'], gladki=True).kula(x1, y, z, 0.016, n=16, m=8)
    meb.gotowe()


def uchwyt_poziomy(s, cx, y_lico, z, kier=+1, os_='x', dl=0.128):
    if os_ == 'x':
        s.box(cx - dl / 2, cx + dl / 2, y_lico, y_lico + kier * 0.025, z - 0.006, z + 0.006)
    else:
        s.box(y_lico, y_lico + kier * 0.025, cx - dl / 2, cx + dl / 2, z - 0.006, z + 0.006)


def wykonczenie():
    kol = L.kolekcja('M_Wykonczenie')
    for nazwa in ('V2_Sciany', 'V2_Podciagi'):
        for ob in bpy.data.collections[nazwa].objects:
            ob.data.materials.clear()
            ob.data.materials.append(M['sciana'])
    for ob in bpy.data.collections['V2_Podlogi'].objects:
        ob.data.materials.clear()
        ob.data.materials.append(M['gres'] if ob.name == 'Podloga_lazienka' else M['panele'])
    for ob in bpy.data.collections['V2_Sufit'].objects:
        ob.data.materials.clear()
        ob.data.materials.append(M['sufit'])
    for nazwa, kolor, rough in (('V2_grzejnik', (0.88, 0.88, 0.87), 0.3), ('V2_rama', (0.90, 0.90, 0.89), 0.35)):
        m = bpy.data.materials.get(nazwa)
        if m:
            m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*kolor, 1)
            m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = rough
    sz = bpy.data.materials.get('V2_szklo')
    if sz:
        b = sz.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (0.9, 0.95, 0.95, 1)
        b.inputs['Alpha'].default_value = 0.08
        b.inputs['Roughness'].default_value = 0.0
    dw = bpy.data.objects.get('Drzwi_wejsciowe_skrzydlo')
    if dw:
        dw.data.materials.clear()
        dw.data.materials.append(M['drzwi_wej'])
    kl = Mebel('Klamka_wejscie', kol)
    kl.s(M['stal'], bevel=0.003, seg=1).box(-0.93, -0.80, -0.05, -0.025, 1.02, 1.04)
    kl.s(M['stal'], bevel=0.003, seg=1).box(-0.95, -0.91, -0.05, -0.045, 0.96, 1.18)
    kl.gotowe()
    for nazwa, d in W.DRZWI.items():
        if d['os'] != 'y':
            continue
        meb = Mebel('Skrzydlo_' + nazwa, kol)
        sk = d['skrzydlo']
        x_in = d['sciana'] if d['do_wnetrza'] < 0 else d['sciana'] + 0.10
        xa, xb = sorted((x_in, x_in + d['do_wnetrza'] * sk))
        yz = d['zawias']
        ya, yb = (yz - 0.04, yz) if yz > d['od'] + 0.1 else (yz + 0.03, yz + 0.07)
        meb.s(M['biel_drzwi'], bevel=0.003, seg=1).box(xa, xb, ya, yb, 0.01, 2.03)
        hx = xa + 0.06 if d['do_wnetrza'] < 0 else xb - 0.06
        for yy in (ya - 0.02, yb):
            meb.s(M['czarny'], bevel=0.002, seg=1).box(hx if d['do_wnetrza'] < 0 else hx - 0.11, hx + 0.11 if d['do_wnetrza'] < 0 else hx,
                                                       yy, yy + 0.02, 1.02, 1.04)
        fr = meb.s(M['biel_drzwi'], bevel=0.002, seg=1)
        t0, t1 = d['sciana'], d['sciana'] + 0.10
        fr.box(t0 - 0.012, t1 + 0.012, d['od'], d['od'] + 0.03, 0, 2.06)
        fr.box(t0 - 0.012, t1 + 0.012, d['do'] - 0.03, d['do'], 0, 2.06)
        fr.box(t0 - 0.012, t1 + 0.012, d['od'], d['do'], 2.03, 2.10)
        meb.gotowe()
    ext = L.kolekcja('M_Otoczenie')
    yb0, yb1 = W.Y['pln'] + 0.25, W.Y['pln'] + 1.45
    ML.box('Balkon_plyta', M['beton'], ext, -0.05, 3.45, yb0, yb1, -0.20, -0.02)
    bal = Mebel('Balkon_balustrada', ext)
    s = bal.s(M['grafit'])
    s.box(-0.05, 3.45, yb1 - 0.05, yb1, 1.06, 1.10)
    s.box(-0.05, 3.45, yb1 - 0.05, yb1, 0.06, 0.10)
    for xx in (-0.05, 3.41):
        s.box(xx, xx + 0.04, yb0, yb1, 1.06, 1.10)
        s.box(xx, xx + 0.04, yb0, yb1, 0.06, 0.10)
    x = 0.0
    while x < 3.42:
        s.box(x, x + 0.015, yb1 - 0.035, yb1 - 0.02, 0.10, 1.06)
        x += 0.11
    yy = yb0
    while yy < yb1:
        for xx in (-0.035, 3.425):
            s.box(xx, xx + 0.015, yy, yy + 0.015, 0.10, 1.06)
        yy += 0.11
    bal.gotowe()
    ML.box('Teren', M['trawa'], ext, -40, 48, 9.5, 60, -9.0, -8.9)
    plytki_lazienka(kol)


def plytki_lazienka(kol):
    t, zt = 0.008, 2.00
    sx, sy = L.Siatka(), L.Siatka()
    xz, xl, ys = W.X['zach'], W.X['laz1'], W.Y['szacht1']
    xs, yn = W.X['szacht_laz1'], W.Y['laz1']
    sx.box(xz, xz + t, ys, yn, 0.0, zt)
    sx.box(xs, xs + t, 0.0, ys, 0.0, zt)
    sx.box(xl - t, xl, 0.0, 1.14, 0.0, zt)
    sx.box(xl - t, xl, 2.04, yn, 0.0, zt)
    sy.box(xs + t, xl - t, 0.0, t, 0.0, zt)
    sy.box(xz + t, xs, ys, ys + t, 0.0, zt)
    sy.box(xz + t, xl - t, yn - t, yn, 0.0, zt)
    sx.obiekt('Glazura_x', M['glazura_x'], kol)
    sy.obiekt('Glazura_y', M['glazura_y'], kol)


def kuchnia():
    kol = L.kolekcja('M_Kuchnia')
    meb = Mebel('Kuchnia_METOD_VEDDINGE', kol)
    fr = meb.s(M['front'], bevel=0.0015, seg=1)
    kor = meb.s(M['korpus'])
    blat = meb.s(M['blat'], bevel=0.002, seg=1)
    uch = meb.s(M['czarny'], bevel=0.002, seg=1)
    g = 0.003
    yf = 0.60
    xs0 = W.X['szacht1']
    kor.box(xs0, W.X['wsch'], 0.0, 0.55, 0.0, Z_COK)
    kor.box(KX + 0.05, W.X['wsch'], 0.55, 1.48, 0.0, Z_COK)
    fr.box(xs0, W.X['wsch'], 0.55, 0.56, 0.0, Z_COK)
    fr.box(KX + 0.05, KX + 0.06, 0.56, 1.48, 0.0, Z_COK)
    kor.box(xs0, W.X['wsch'], 0.0, yf, Z_COK, Z_BLAT)
    kor.box(KX, W.X['wsch'], yf, 1.48, Z_COK, Z_BLAT)
    fr.box(xs0, xs0 + 0.04, yf, yf + 0.019, Z_COK, Z_BLAT)
    fr.box(1.75 + g, 2.35 - g, yf, yf + 0.019, Z_COK + g, 0.28 - g)
    uchwyt_poziomy(uch, 2.05, yf + 0.019, 0.24)
    meb.s(M['czarne_szklo'], bevel=0.002, seg=1).box(1.75 + g, 2.35 - g, yf, yf + 0.02, 0.28 + g, Z_BLAT - g)
    meb.s(M['stal'], gladki=True).cyl_os((1.80, yf + 0.05, 0.82), (2.30, yf + 0.05, 0.82), 0.008, n=12)
    for xx in (1.82, 2.28):
        meb.s(M['stal'], gladki=True).cyl_os((xx, yf + 0.02, 0.82), (xx, yf + 0.05, 0.82), 0.006, n=10)
    fr.box(2.35 + g, KX - g, yf, yf + 0.019, Z_COK + g, Z_BLAT - g)
    uchwyt_poziomy(uch, 2.49, yf + 0.019, Z_BLAT - 0.06, dl=0.096)
    xf = KX - 0.019
    fr.box(xf, KX, 0.63 + g, 0.88 - g, Z_COK + g, Z_BLAT - g)
    uchwyt_poziomy(uch, 0.755, xf, Z_BLAT - 0.06, kier=-1, os_='y', dl=0.096)
    fr.box(xf, KX, 0.88 + g, 1.48 - g, Z_COK + g, Z_BLAT - g)
    uchwyt_poziomy(uch, 1.18, xf, Z_BLAT - 0.06, kier=-1, os_='y')
    blat.box(xs0, W.X['wsch'], 0.0, 0.635, Z_BLAT, ZB)
    blat.box(KX - 0.035, W.X['wsch'], 0.635, 1.48, Z_BLAT, ZB)
    meb.s(M['czarne_szklo'], bevel=0.003, seg=1).box(1.77, 2.33, 0.05, 0.57, ZB, ZB + 0.005)
    st = meb.s(M['stal'], bevel=0.004, seg=2)
    st.box(2.665, 3.135, 0.79, 1.48, ZB, ZB + 0.003)
    for yy in range(8):
        st.box(2.72, 3.08, 0.83 + yy * 0.028, 0.83 + yy * 0.028 + 0.012, ZB + 0.003, ZB + 0.006)
    meb.s(M['grafit'], bevel=0.01, seg=2).box(2.70, 3.10, 1.10, 1.43, ZB + 0.003, ZB + 0.0035)
    b = meb.s(M['czarny'], gladki=True)
    b.cyl(3.17, 1.265, 0.025, ZB, ZB + 0.04, n=20)
    b.cyl_os((3.17, 1.265, ZB), (3.17, 1.265, ZB + 0.38), 0.013, n=16)
    b.cyl_os((3.17, 1.265, ZB + 0.38), (2.92, 1.265, ZB + 0.38), 0.012, n=16)
    b.cyl_os((2.92, 1.265, ZB + 0.38), (2.92, 1.265, ZB + 0.30), 0.014, n=16)
    b.box(3.155, 3.185, 1.235, 1.245, ZB + 0.12, ZB + 0.20)
    lod = Mebel('Lodowka_przyklad', kol)
    lod.s(M['agd'], bevel=0.006, seg=2).box(2.565, W.X['wsch'] - 0.01, 1.485, 2.075, 0.0, 1.796)
    lod.s(M['korpus']).box(2.560, 2.565, 1.49, 2.07, 1.17, 1.18)
    lod.s(M['grafit'], bevel=0.004, seg=1).box(2.545, 2.565, 1.50, 1.52, 1.25, 1.55)
    lod.s(M['grafit'], bevel=0.004, seg=1).box(2.545, 2.565, 1.50, 1.52, 0.85, 1.10)
    lod.gotowe()
    okap = meb.s(M['agd'], bevel=0.004, seg=1)
    okap.box(1.75, 2.35, 0.0, 0.51, 1.72, 1.85)
    meb.s(M['grafit']).box(1.78, 2.32, 0.03, 0.48, 1.718, 1.72)
    kor.box(2.35, 3.15, 0.0, 0.37, Z_G0, Z_G1)
    for xa, xb_, hx in ((2.35, 2.75, 2.71), (2.75, 3.15, 2.79)):
        fr.box(xa + g, xb_ - g, 0.37, 0.389, Z_G0 + g, Z_G1 - g)
        uch.box(hx - 0.006, hx + 0.006, 0.389, 0.414, Z_G0 + 0.04, Z_G0 + 0.168)
    fr.box(3.15, W.X['wsch'], 0.0, 0.389, Z_G0, Z_G1)
    xg = W.X['wsch'] - 0.37
    kor.box(xg, W.X['wsch'], 0.88, 1.48, Z_G0, Z_G1)
    fr.box(xg - 0.019, xg, 0.88 + g, 1.48 - g, Z_G0 + g, Z_G1 - g)
    uch.box(xg - 0.044, xg - 0.019, 0.92 - 0.006, 0.92 + 0.006, Z_G0 + 0.04, Z_G0 + 0.168)
    meb.s(M['led']).box(2.37, 3.13, 0.30, 0.32, Z_G0 - 0.006, Z_G0 - 0.002)
    meb.s(M['led']).box(xg + 0.03, xg + 0.05, 0.90, 1.46, Z_G0 - 0.006, Z_G0 - 0.002)
    meb.gotowe()
    ML.swiatlo_punkt('LED_pd', kol, (2.75, 0.31, Z_G0 - 0.01), 18, CIEPLE, typ='AREA', rozmiar=(0.76, 0.03))
    ML.swiatlo_punkt('LED_wsch', kol, (xg + 0.04, 1.18, Z_G0 - 0.01), 15, CIEPLE, typ='AREA', rozmiar=(0.03, 0.56))
    d = Mebel('Kuchnia_dodatki', kol)
    d.s(M['blat'], bevel=0.004, seg=2).box(2.45, 2.85, 0.06, 0.32, ZB, ZB + 0.018)
    d.gotowe()
    stol = Mebel('Stol_VIHALS', kol)
    x0, x1, y0, y1 = STOL['x0'], STOL['x1'], STOL['y0'], STOL['y1']
    stol.s(M['front'], bevel=0.004, seg=2).box(x0, x1, y0, y1, 0.72, 0.75)
    nog = stol.s(M['front'], bevel=0.003, seg=1)
    for xx in (x0 + 0.03, x1 - 0.07):
        for yy in (y0 + 0.03, y1 - 0.07):
            nog.box(xx, xx + 0.04, yy, yy + 0.04, 0.0, 0.72)
    nog.box(x0 + 0.05, x1 - 0.05, y0 + 0.05, y0 + 0.07, 0.62, 0.72)
    nog.box(x0 + 0.05, x1 - 0.05, y1 - 0.07, y1 - 0.05, 0.62, 0.72)
    stol.gotowe()
    cx = (x0 + x1) / 2
    krzeslo(kol, 'Krzeslo_TEODORES_0', cx, y1 - 0.09, +1)
    krzeslo(kol, 'Krzeslo_TEODORES_1', cx, y0 + 0.09, -1)
    lampa_skurup(kol, 'Lampa_SKURUP_aneks', cx, (y0 + y1) / 2, 1.58, kabel_od=W.SUFIT['aneks'], moc=30)


def krzeslo(kol, nazwa, cx, y_przod, kier):
    k = Mebel(nazwa, kol)
    sz, gl = 0.46, 0.44
    ya, yb = sorted((y_przod, y_przod + kier * gl))
    tyl = yb if kier > 0 else ya
    s = k.s(M['front'], bevel=0.008, seg=2)
    s.box(cx - sz / 2, cx + sz / 2, ya, yb, 0.43, 0.46)
    s.box(cx - sz / 2 + 0.02, cx + sz / 2 - 0.02, tyl - (0.03 if kier > 0 else 0.0), tyl + (0.0 if kier > 0 else 0.03), 0.62, 0.80)
    n = k.s(M['front'], gladki=True)
    for xx in (cx - sz / 2 + 0.03, cx + sz / 2 - 0.03):
        n.cyl_os((xx, ya + 0.03, 0.0), (xx, ya + 0.03, 0.43), 0.012, n=10)
        n.cyl_os((xx, yb - 0.03, 0.0), (xx, yb - 0.03, 0.43), 0.012, n=10)
        n.cyl_os((xx, tyl - kier * 0.015, 0.43), (xx, tyl - kier * 0.015, 0.80), 0.011, n=10)
    k.gotowe()


def salon():
    kol = L.kolekcja('M_Salon')
    xf, xb, y0, y1 = SOFA['xf'], SOFA['xb'], SOFA['y0'], SOFA['y1']
    meb = Mebel('Sofa_GRALVIKEN', kol)
    for xx in (xf + 0.06, xb - 0.06):
        for yy in (y0 + 0.06, y1 - 0.06):
            meb.s(M['czarny'], gladki=True).cyl(xx, yy, 0.02, 0.0, 0.10, n=16)
    tap = meb.s(M['sofa'], bevel=0.03, seg=4)
    tap.box(xf + 0.03, xb, y0 + 0.02, y1 - 0.02, 0.10, 0.38)
    ram = meb.s(M['sofa'], bevel=0.045, seg=5)
    ram.box(xf, xb, y0, y0 + 0.13, 0.10, 0.62)
    ram.box(xf, xb, y1 - 0.13, y1, 0.10, 0.62)
    tap.box(xb - 0.17, xb, y0 + 0.13, y1 - 0.13, 0.38, 0.74)
    pod = meb.s(M['sofa'], bevel=0.05, seg=5)
    szer = (y1 - y0 - 0.26) / 3
    for i in range(3):
        ya = y0 + 0.13 + i * szer
        pod.box(xf + 0.02, xb - 0.16, ya + 0.004, ya + szer - 0.004, 0.38, 0.50)
        pod.box(xb - 0.36, xb - 0.15, ya + 0.006, ya + szer - 0.006, 0.48, 0.88)
    meb.gotowe()
    for i, (y, rz) in enumerate(((y0 + 0.40, 0.15), (y1 - 0.42, -0.12))):
        p = Mebel(f'Poduszka_SVARTPOPPEL_{i}', kol, loc=(xb - 0.46, y, 0.71), rot=(0, 0.28, rz))
        p.s(M['len_krem'], bevel=0.07, seg=6).box(-0.07, 0.07, -0.24, 0.24, -0.23, 0.23)
        p.gotowe()
    kc = Mebel('Pled_GUNNEMOR', kol)
    kc.s(M['len_szary'], bevel=0.01, seg=2).box(xf - 0.01, xb - 0.15, y1 - 0.13, y1 - 0.01, 0.62, 0.64)
    kc.s(M['len_szary'], bevel=0.01, seg=2).box(xf - 0.03, xf - 0.01, y1 - 0.13, y1 - 0.01, 0.22, 0.64)
    kc.gotowe()
    dy = Mebel('Dywan_LOKALTAG', kol)
    dy.s(M['dywan'], bevel=0.006, seg=1).box(0.50, 2.10, 3.76, 5.99, 0.0, 0.010)
    dy.gotowe()
    st = Mebel('Stolik_LACK', kol)
    xa, xb2, ya, yb = 1.15, 1.70, 4.43, 5.33
    s = st.s(M['front'], bevel=0.004, seg=2)
    s.box(xa, xb2, ya, yb, 0.40, 0.45)
    s.box(xa + 0.02, xb2 - 0.02, ya + 0.02, yb - 0.02, 0.10, 0.12)
    for xx in (xa, xb2 - 0.05):
        for yy in (ya, yb - 0.05):
            s.box(xx, xx + 0.05, yy, yy + 0.05, 0.0, 0.40)
    st.gotowe()
    tv0, tv1 = 4.70, 5.90
    rtv = Mebel('RTV_LACK', kol)
    x0 = W.X['sal0']
    r = rtv.s(M['front'], bevel=0.003, seg=1)
    r.box(x0, x0 + 0.35, tv0, tv1, 0.0, 0.05)
    r.box(x0, x0 + 0.35, tv0, tv1, 0.31, 0.36)
    for yy in (tv0, (tv0 + tv1) / 2 - 0.025, tv1 - 0.05):
        r.box(x0, x0 + 0.35, yy, yy + 0.05, 0.05, 0.31)
    rtv.s(M['korpus']).box(x0, x0 + 0.01, tv0 + 0.05, tv1 - 0.05, 0.05, 0.31)
    rtv.gotowe()
    tvc = (tv0 + tv1) / 2
    tv = Mebel('TV_43_przyklad', kol)
    tw, th = 0.965, 0.565
    zt = 0.36 + 0.075
    tv.s(M['czarny'], bevel=0.003, seg=1).box(x0 + 0.13, x0 + 0.17, tvc - tw / 2, tvc + tw / 2, zt, zt + th)
    tv.s(M['ekran']).box(x0 + 0.17, x0 + 0.171, tvc - tw / 2 + 0.008, tvc + tw / 2 - 0.008, zt + 0.008, zt + th - 0.008)
    for yy in (tvc - 0.38, tvc + 0.38):
        tv.s(M['czarny']).box(x0 + 0.06, x0 + 0.24, yy - 0.01, yy + 0.01, 0.36, 0.37)
        tv.s(M['czarny']).box(x0 + 0.14, x0 + 0.16, yy - 0.01, yy + 0.01, 0.36, zt + 0.02)
    tv.gotowe()
    lp = Mebel('Lampa_TAGARP', kol)
    lx, ly = 2.82, 6.32
    lp.s(M['czarny'], gladki=True).cyl(lx, ly, 0.13, 0.0, 0.02, n=32)
    lp.s(M['czarny'], gladki=True).cyl_os((lx, ly, 0.02), (lx, ly, 1.55), 0.011, n=12)
    ML.obrot(lp.s(M['opal'], gladki=True), lx, ly, [(0.04, 0.0), (0.12, 0.18), (0.118, 0.182), (0.038, 0.004)], n=40, z0=1.55)
    lp.gotowe()
    ML.swiatlo_punkt('Lampa_TAGARP_L', kol, (lx, ly, 1.68), 15, CIEPLE, r=0.06)
    yk = W.Y['pln'] - 0.09
    karnisz(kol, 'Karnisz_HUGAD_salon', 0.25, 2.58, yk, H - 0.10)
    zaslona(kol, 'Zaslona_MERETE_salon_L', 0.27, 0.60, yk - 0.02)
    zaslona(kol, 'Zaslona_MERETE_salon_P', 2.30, 2.63, yk - 0.02)
    wstaw('potted_plant_01', kol, (0.30, 6.55, 0.0), 0.4, 0.9)
    lampa_skurup(kol, 'Lampa_SKURUP_salon', W.SUFIT['salon'][0], W.SUFIT['salon'][1], 1.75, moc=35)


def szafa_pax(kol, nazwa, x0, x1, y_tyl, y_przod, drzwi):
    sz = Mebel(nazwa, kol)
    kier = 1 if y_przod > y_tyl else -1
    hz = 2.364
    yf = y_przod - kier * 0.02
    sz.s(M['korpus']).box(x0, x1, min(y_tyl, yf), max(y_tyl, yf), 0.0, hz)
    w = (x1 - x0) / drzwi
    for i in range(drzwi):
        xa, xb = x0 + i * w + 0.002, x0 + (i + 1) * w - 0.002
        sz.s(M['front'], bevel=0.002, seg=1).box(xa, xb, min(yf, y_przod), max(yf, y_przod), 0.002, hz - 0.002)
        hx = xb - 0.04 if i % 2 == 0 else xa + 0.04
        sz.s(M['czarny'], bevel=0.002, seg=1).box(hx - 0.006, hx + 0.006, min(y_przod, y_przod + kier * 0.025), max(y_przod, y_przod + kier * 0.025), 0.98, 1.17)
    sz.gotowe()


def przedpokoj():
    kol = L.kolekcja('M_Przedpokoj')
    szafa_pax(kol, 'Szafa_PAX_100_hol', W.X['hol0'], W.X['hol0'] + 1.00, W.Y['hol1'], W.Y['hol1'] - 0.60, 2)
    bs = Mebel('Szafka_BISSA', kol)
    xa, xb = 0.06, 0.55
    bs.s(M['korpus']).box(xa, xb, 0.0, 0.28, 0.0, 1.35)
    for z0, z1 in ((0.0, 0.41), (0.41, 0.82), (0.82, 1.23)):
        bs.s(M['front'], bevel=0.002, seg=1).box(xa + 0.003, xb - 0.003, 0.28, 0.298, z0 + 0.003, z1 - 0.003)
        bs.s(M['korpus'], gladki=True).cyl_os(((xa + xb) / 2, 0.298, z1 - 0.06), ((xa + xb) / 2, 0.318, z1 - 0.06), 0.012, n=16)
    bs.s(M['front'], bevel=0.002, seg=1).box(xa, xb, 0.0, 0.30, 1.23, 1.35)
    bs.gotowe()
    wi = Mebel('Wieszak_TJUSIG', kol)
    wx = 0.67
    wi.s(M['czarny'], bevel=0.002, seg=1).box(wx - 0.012, wx + 0.012, 0.0, 0.015, 1.10, 1.88)
    for k in range(5):
        zz = 1.15 + k * 0.165
        wi.s(M['czarny'], gladki=True).cyl_os((wx, 0.015, zz), (wx, 0.07, zz + 0.02), 0.006, n=8)
    wi.gotowe()
    lu = Mebel('Lustro_NISSEDAL', kol)
    xl = W.X['szacht0']
    lu.s(M['czarny'], bevel=0.003, seg=1).box(xl - 0.022, xl, 0.10, 0.50, 0.45, 1.95)
    lu.s(M['lustro']).box(xl - 0.024, xl - 0.022, 0.12, 0.48, 0.47, 1.93)
    lu.gotowe()
    plafon(kol, 'Lampa_KARRNOCKA_hol', W.SUFIT['przedpokoj'][0], W.SUFIT['przedpokoj'][1], 0.185, 0.13, moc=25)


def sypialnia():
    kol = L.kolekcja('M_Sypialnia')
    x0, x1, y0, y1 = LOZKO['x0'], LOZKO['x1'], LOZKO['y0'], LOZKO['y1']
    meb = Mebel('Lozko_BRIMNES', kol)
    rama = meb.s(M['front'], bevel=0.006, seg=2)
    rama.box(x0, x0 + 0.04, y0, y1, 0.0, LOZKO['szczyt'])
    rama.box(x0 + 0.04, x1 - 0.03, y0, y1, 0.02, 0.36)
    rama.box(x1 - 0.03, x1, y0, y1, 0.02, 0.42)
    for ya, yb in ((y0 - 0.004, y0), (y1, y1 + 0.004)):
        for xa, xb in ((x0 + 0.30, x0 + 1.05), (x0 + 1.08, x1 - 0.30)):
            meb.s(M['czarny']).box((xa + xb) / 2 - 0.06, (xa + xb) / 2 + 0.06, ya, yb, 0.26, 0.272)
    meb.s(M['materac'], bevel=0.04, seg=3).box(x0 + 0.05, x1 - 0.04, y0 + 0.03, y1 - 0.03, 0.30, 0.50)
    meb.s(M['len_szary'], bevel=0.05, seg=4).box(x0 + 0.55, x1 - 0.03, y0 + 0.01, y1 - 0.01, 0.47, 0.57)
    meb.s(M['len_krem'], bevel=0.03, seg=3).box(x1 - 0.55, x1 - 0.04, y0 - 0.01, y1 + 0.01, 0.56, 0.595)
    pod = meb.s(M['len_bialy'], bevel=0.07, seg=5)
    pod.box(x0 + 0.08, x0 + 0.26, y0 + 0.10, y0 + 0.78, 0.50, 0.74)
    pod.box(x0 + 0.08, x0 + 0.26, y1 - 0.78, y1 - 0.10, 0.50, 0.74)
    meb.gotowe()
    for i, (ya, yb) in enumerate(((y0 - 0.43, y0 - 0.04), (y1 + 0.04, y1 + 0.43))):
        sn = Mebel(f'Stolik_BRIMNES_{i}', kol)
        sn.s(M['korpus']).box(W.X['zach'], W.X['zach'] + 0.41, ya, yb, 0.0, 0.53)
        sn.s(M['front'], bevel=0.002, seg=1).box(W.X['zach'] + 0.41, W.X['zach'] + 0.428, ya + 0.003, yb - 0.003, 0.33, 0.50)
        sn.s(M['cien']).box(W.X['zach'] + 0.39, W.X['zach'] + 0.41, ya + 0.02, yb - 0.02, 0.05, 0.31)
        sn.s(M['czarny'], gladki=True).cyl_os((W.X['zach'] + 0.428, (ya + yb) / 2, 0.415), (W.X['zach'] + 0.448, (ya + yb) / 2, 0.415), 0.012, n=12)
        sn.gotowe()
    szafa_pax(kol, 'Szafa_PAX_200_sypialnia', W.X['zach'], W.X['zach'] + 2.00, W.Y['syp0'], W.Y['syp0'] + 0.60, 4)
    yk = W.Y['pln'] - 0.09
    karnisz(kol, 'Karnisz_HUGAD_sypialnia', -2.42, -0.62, yk, H - 0.10)
    zaslona(kol, 'Zaslona_MERETE_syp_L', -2.29, -2.00, yk - 0.03)
    zaslona(kol, 'Zaslona_MERETE_syp_P', -0.93, -0.64, yk - 0.02)
    wstaw('potted_plant_01', kol, (-0.40, 6.62, 0.0), 1.2, 0.8)
    plafon(kol, 'Lampa_KARRNOCKA_syp', W.SUFIT['sypialnia'][0], W.SUFIT['sypialnia'][1], 0.185, 0.13, moc=30)


def lazienka():
    kol = L.kolekcja('M_Lazienka')
    t = 0.008
    xz, xl, yn = W.X['zach'] + t, W.X['laz1'] - t, W.Y['laz1'] - t
    wa = Mebel('Wanna_BARI', kol)
    x0, x1, y0, y1 = xz, xz + 1.70, yn - 0.70, yn
    c = wa.s(M['ceramika'], bevel=0.01, seg=2)
    c.box(x0, x1 - 0.02, y0, y0 + 0.02, 0.0, 0.52)
    c.box(x1 - 0.02, x1, y0, y1, 0.0, 0.52)
    c.box(x0, x1, y0, y0 + 0.07, 0.52, 0.56)
    c.box(x0, x1, y1 - 0.06, y1, 0.52, 0.56)
    c.box(x0, x0 + 0.06, y0 + 0.07, y1 - 0.06, 0.52, 0.56)
    c.box(x1 - 0.07, x1, y0 + 0.07, y1 - 0.06, 0.52, 0.56)
    w = wa.s(M['ceramika_wn'], bevel=0.03, seg=3)
    w.box(x0 + 0.06, x1 - 0.07, y0 + 0.07, y1 - 0.06, 0.10, 0.12)
    w.box(x0 + 0.06, x0 + 0.08, y0 + 0.07, y1 - 0.06, 0.12, 0.52)
    w.box(x1 - 0.09, x1 - 0.07, y0 + 0.07, y1 - 0.06, 0.12, 0.52)
    w.box(x0 + 0.08, x1 - 0.09, y0 + 0.07, y0 + 0.09, 0.12, 0.52)
    w.box(x0 + 0.08, x1 - 0.09, y1 - 0.08, y1 - 0.06, 0.12, 0.52)
    wa.s(M['chrom'], gladki=True).cyl(x0 + 0.22, (y0 + y1) / 2, 0.025, 0.12, 0.123, n=20)
    wa.gotowe()
    ba = Mebel('Bateria_KARIYA_Maza', kol)
    yb = W.Y['laz1'] - 0.40
    ch = ba.s(M['chrom'], gladki=True)
    ch.cyl_os((xz, yb - 0.075, 0.84), (xz + 0.05, yb - 0.075, 0.84), 0.012, n=12)
    ch.cyl_os((xz, yb + 0.075, 0.84), (xz + 0.05, yb + 0.075, 0.84), 0.012, n=12)
    ch.cyl_os((xz + 0.05, yb - 0.11, 0.84), (xz + 0.05, yb + 0.11, 0.84), 0.025, n=20)
    ch.cyl_os((xz + 0.05, yb, 0.84), (xz + 0.20, yb, 0.82), 0.012, n=12)
    ch.cyl_os((xz + 0.03, yn - 0.10, 1.10), (xz + 0.03, yn - 0.10, 1.75), 0.011, n=12)
    for zz in (1.10, 1.75):
        ch.cyl_os((xz, yn - 0.10, zz), (xz + 0.03, yn - 0.10, zz), 0.012, n=10)
    ch.box(xz + 0.02, xz + 0.06, yn - 0.12, yn - 0.08, 1.52, 1.56)
    ch.cyl_os((xz + 0.06, yn - 0.10, 1.48), (xz + 0.10, yn - 0.10, 1.70), 0.015, n=12)
    ch.cyl_os((xz + 0.10, yn - 0.10, 1.70), (xz + 0.13, yn - 0.10, 1.76), 0.035, n=20)
    ba.gotowe()
    pa = Mebel('Parawan_CALERA', kol)
    pa.s(M['szklo_cien']).box(xz, xz + 0.85, y0 + 0.02, y0 + 0.026, 0.56, 1.96)
    cz = pa.s(M['czarny'])
    cz.box(xz, xz + 0.02, y0 + 0.016, y0 + 0.032, 0.56, 1.96)
    cz.box(xz, xz + 0.85, y0 + 0.016, y0 + 0.032, 1.94, 1.96)
    cz.box(xz + 0.83, xz + 0.85, y0 + 0.016, y0 + 0.032, 0.56, 1.96)
    pa.gotowe()
    um = Mebel('Umywalka_ENHET_TVALLEN', kol)
    ya, yb2 = 0.77, 1.41
    um.s(M['korpus']).box(xz, xz + 0.31, ya + 0.01, yb2 - 0.01, 0.22, 0.82)
    um.s(M['front'], bevel=0.002, seg=1).box(xz + 0.31, xz + 0.328, ya + 0.013, yb2 - 0.013, 0.223, 0.817)
    um.s(M['czarny'], bevel=0.002, seg=1).box(xz + 0.328, xz + 0.35, (ya + yb2) / 2 - 0.06, (ya + yb2) / 2 + 0.06, 0.77, 0.782)
    um.s(M['ceramika'], bevel=0.008, seg=2).box(xz, xz + 0.34, ya, yb2, 0.82, 0.86)
    um.s(M['ceramika_wn'], bevel=0.03, seg=3).box(xz + 0.08, xz + 0.30, ya + 0.08, yb2 - 0.08, 0.859, 0.861)
    ch2 = um.s(M['chrom'], gladki=True)
    ch2.cyl(xz + 0.045, (ya + yb2) / 2, 0.022, 0.86, 1.01, n=20)
    ch2.cyl_os((xz + 0.045, (ya + yb2) / 2, 0.99), (xz + 0.16, (ya + yb2) / 2, 0.985), 0.011, n=12)
    ch2.cyl_os((xz + 0.03, (ya + yb2) / 2, 1.01), (xz + 0.08, (ya + yb2) / 2, 1.03), 0.006, n=8)
    um.gotowe()
    lu = Mebel('Lustro_NYSJON', kol)
    lu.s(M['front'], bevel=0.003, seg=1).box(xz, xz + 0.10, 0.84, 1.34, 1.06, 1.09)
    lu.s(M['front'], bevel=0.003, seg=1).box(xz, xz + 0.015, 0.84, 1.34, 1.09, 1.72)
    lu.s(M['lustro']).box(xz + 0.015, xz + 0.017, 0.85, 1.33, 1.10, 1.71)
    lu.gotowe()
    wc = Mebel('WC_TAZA', kol)
    cxw = -2.12
    cw = wc.s(M['ceramika'], gladki=True)
    elipsa(cw, cxw, 0.40, 0.13, 0.17, 0.0, 0.30)
    elipsa(cw, cxw, 0.43, 0.18, 0.22, 0.30, 0.39)
    wc.s(M['ceramika'], bevel=0.008, seg=2).box(cxw - 0.12, cxw + 0.12, 0.17, 0.26, 0.0, 0.39)
    elipsa(wc.s(M['agd'], gladki=True), cxw, 0.44, 0.185, 0.215, 0.39, 0.41)
    wc.s(M['ceramika'], bevel=0.015, seg=3).box(cxw - 0.18, cxw + 0.18, t, 0.18, 0.39, 0.78)
    wc.s(M['ceramika'], bevel=0.01, seg=2).box(cxw - 0.19, cxw + 0.19, t, 0.19, 0.78, 0.80)
    wc.s(M['chrom'], gladki=True).cyl(cxw, 0.10, 0.025, 0.80, 0.806, n=20)
    wc.gotowe()
    pr = Mebel('Pralka_przyklad', kol)
    px0, px1, py1 = -1.83, xl - 0.005, t + 0.45
    pr.s(M['agd'], bevel=0.01, seg=2).box(px0, px1, t, py1, 0.02, 0.85)
    pr.s(M['grafit']).box(px0 + 0.02, px1 - 0.02, py1, py1 + 0.002, 0.74, 0.82)
    cxp = (px0 + px1) / 2
    pr.s(M['chrom'], gladki=True).cyl_os((cxp, py1, 0.42), (cxp, py1 + 0.03, 0.42), 0.17, n=40)
    pr.s(M['czarne_szklo'], gladki=True).cyl_os((cxp, py1 + 0.03, 0.42), (cxp, py1 + 0.035, 0.42), 0.13, n=40)
    pr.s(M['czarny'], gladki=True).cyl_os((px1 - 0.09, py1, 0.78), (px1 - 0.09, py1 + 0.02, 0.78), 0.025, n=20)
    pr.gotowe()
    rc = Mebel('Recznik', kol)
    rc.s(M['len_szary'], bevel=0.01, seg=2).box(xl - 0.11, xl - 0.08, 0.22, 0.59, 1.35, 1.85)
    rc.gotowe()
    plafon(kol, 'Plafon_CARTHAMUS_laz', W.SUFIT['lazienka'][0], W.SUFIT['lazienka'][1], 0.11, 0.074, moc=30)


def swiatlo_dzienne():
    sc = bpy.context.scene
    w = sc.world
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_WORLD':
            nt.nodes.remove(n)
    sky = nt.nodes.new('ShaderNodeTexSky')
    el, az = math.radians(16), math.radians(320)
    try:
        sky.sky_type = 'NISHITA'
    except Exception:
        pass
    try:
        sky.sun_elevation = el
        sky.sun_rotation = az
        sky.sun_intensity = 0.6
        sky.altitude = 200
    except Exception:
        pass
    bg = nt.nodes.new('ShaderNodeBackground')
    bg.inputs['Strength'].default_value = 0.3
    out = nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])
    kol = L.kolekcja('M_Swiatlo')
    d = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
    sd = bpy.data.lights.new('Slonce', 'SUN')
    sd.energy = 3.0
    sd.angle = math.radians(1.5)
    sd.color = (1.0, 0.82, 0.62)
    so = bpy.data.objects.new('Slonce', sd)
    so.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    kol.objects.link(so)
    for nazwa, (x0, x1, z0, z1) in (('Okno_balkon', (0.50, 2.30, 0.0, W.H_BALKON)), ('Okno_syp', (-2.25, -0.80, 0.86, 2.41))):
        ld = bpy.data.lights.new(nazwa + '_portal', 'AREA')
        ld.shape = 'RECTANGLE'
        ld.size = x1 - x0
        ld.size_y = z1 - z0
        ld.cycles.is_portal = True
        ob = bpy.data.objects.new(nazwa + '_portal', ld)
        ob.location = ((x0 + x1) / 2, W.Y['pln'] + 0.16, (z0 + z1) / 2)
        ob.rotation_euler = (-math.pi / 2, 0, 0)
        kol.objects.link(ob)


def kamery():
    kol = L.kolekcja('M_Kamery')

    def kam(nazwa, loc, cel, lens=17):
        cd = bpy.data.cameras.new(nazwa)
        cd.lens = lens
        cd.clip_start = 0.05
        cd.clip_end = 60
        ob = bpy.data.objects.new(nazwa, cd)
        ob.location = loc
        ob.rotation_euler = (Vector(cel) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        kol.objects.link(ob)

    kam('R_salon', (0.45, 3.05, 1.50), (2.55, 6.30, 0.95), lens=16)
    kam('R_salon_tv', (2.45, 6.50, 1.45), (0.10, 4.10, 0.95), lens=16)
    kam('R_kuchnia', (1.45, 3.00, 1.65), (2.70, 0.35, 0.95), lens=15)
    kam('R_przedpokoj', (-0.35, 2.08, 1.58), (0.25, 0.0, 1.00), lens=15)
    kam('R_sypialnia', (-0.30, 3.78, 1.55), (-2.45, 5.55, 0.80), lens=16)
    kam('R_sypialnia_szafa', (-0.35, 6.70, 1.55), (-2.05, 3.30, 1.00), lens=16)
    kam('R_lazienka', (-1.32, 0.78, 1.62), (-2.55, 2.55, 0.90), lens=14)
    kam('R_lazienka_wc', (-1.62, 2.10, 1.70), (-2.10, 0.0, 0.70), lens=14)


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
    salon()
    przedpokoj()
    sypialnia()
    lazienka()
    swiatlo_dzienne()
    kamery()
    bpy.ops.file.make_paths_absolute()
    bpy.ops.wm.save_as_mainfile(filepath=PLIK)
    print('ZAPISANO', PLIK)


main()
