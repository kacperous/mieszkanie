import math
import bpy
import bmesh
from mathutils import Vector, Matrix

FONT_PATH = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_BOLD_PATH = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_fonty = {}


def font(bold=False):
    klucz = 'b' if bold else 'r'
    if klucz not in _fonty:
        _fonty[klucz] = bpy.data.fonts.load(FONT_BOLD_PATH if bold else FONT_PATH, check_existing=True)
    return _fonty[klucz]


def wyczysc_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.length_unit = 'CENTIMETERS'
    if sc.world is None:
        sc.world = bpy.data.worlds.new('Swiat')
    return sc


def kolekcja(nazwa, rodzic=None):
    k = bpy.data.collections.get(nazwa)
    if k is None:
        k = bpy.data.collections.new(nazwa)
        (rodzic or bpy.context.scene.collection).children.link(k)
    return k


def material(nazwa, kolor, rough=0.6, metal=0.0, emisja=0.0, alpha=1.0):
    m = bpy.data.materials.get(nazwa)
    if m is None:
        m = bpy.data.materials.new(nazwa)
    m.diffuse_color = (kolor[0], kolor[1], kolor[2], alpha)
    m.roughness = rough
    m.metallic = metal
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (kolor[0], kolor[1], kolor[2], 1.0)
        bsdf.inputs['Roughness'].default_value = rough
        bsdf.inputs['Metallic'].default_value = metal
        if alpha < 1.0:
            bsdf.inputs['Alpha'].default_value = alpha
        if emisja > 0:
            bsdf.inputs['Emission Color'].default_value = (kolor[0], kolor[1], kolor[2], 1.0)
            bsdf.inputs['Emission Strength'].default_value = emisja
    return m


class Siatka:
    def __init__(self):
        self.v = []
        self.f = []

    def box(self, x0, x1, y0, y1, z0, z1):
        x0, x1 = sorted((x0, x1))
        y0, y1 = sorted((y0, y1))
        z0, z1 = sorted((z0, z1))
        if x1 - x0 < 1e-5 or y1 - y0 < 1e-5 or z1 - z0 < 1e-5:
            return
        b = len(self.v)
        for z in (z0, z1):
            for (x, y) in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
                self.v.append((x, y, z))
        self.f += [(b, b + 3, b + 2, b + 1), (b + 4, b + 5, b + 6, b + 7), (b, b + 1, b + 5, b + 4),
                   (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7)]

    def quad(self, pts):
        b = len(self.v)
        self.v += [tuple(p) for p in pts]
        self.f.append(tuple(range(b, b + len(pts))))

    def cyl(self, cx, cy, r, z0, z1, n=24):
        b = len(self.v)
        for z in (z0, z1):
            for i in range(n):
                a = 2 * math.pi * i / n
                self.v.append((cx + r * math.cos(a), cy + r * math.sin(a), z))
        self.f.append(tuple(b + i for i in reversed(range(n))))
        self.f.append(tuple(b + n + i for i in range(n)))
        for i in range(n):
            j = (i + 1) % n
            self.f.append((b + i, b + j, b + n + j, b + n + i))

    def cyl_os(self, p0, p1, r, n=16):
        p0, p1 = Vector(p0), Vector(p1)
        d = (p1 - p0)
        if d.length < 1e-6:
            return
        d.normalize()
        a = Vector((1, 0, 0)) if abs(d.x) < 0.9 else Vector((0, 1, 0))
        u = d.cross(a).normalized()
        w = d.cross(u).normalized()
        b = len(self.v)
        for p in (p0, p1):
            for i in range(n):
                t = 2 * math.pi * i / n
                self.v.append(tuple(p + r * (math.cos(t) * u + math.sin(t) * w)))
        self.f.append(tuple(b + i for i in reversed(range(n))))
        self.f.append(tuple(b + n + i for i in range(n)))
        for i in range(n):
            j = (i + 1) % n
            self.f.append((b + i, b + j, b + n + j, b + n + i))

    def kula(self, cx, cy, cz, r, n=24, m=12, sz=1.0):
        b = len(self.v)
        for j in range(1, m):
            ph = math.pi * j / m
            for i in range(n):
                t = 2 * math.pi * i / n
                self.v.append((cx + r * math.sin(ph) * math.cos(t), cy + r * math.sin(ph) * math.sin(t), cz + r * sz * math.cos(ph)))
        top = len(self.v)
        self.v.append((cx, cy, cz + r * sz))
        bot = len(self.v)
        self.v.append((cx, cy, cz - r * sz))
        for j in range(m - 2):
            for i in range(n):
                a = b + j * n + i
                c = b + j * n + (i + 1) % n
                self.f.append((a, c, c + n, a + n))
        for i in range(n):
            self.f.append((top, b + (i + 1) % n, b + i))
            last = b + (m - 2) * n
            self.f.append((bot, last + i, last + (i + 1) % n))

    def obiekt(self, nazwa, mat, kol, gladki=False):
        if not self.v:
            return None
        me = bpy.data.meshes.new(nazwa)
        me.from_pydata(self.v, [], self.f)
        me.validate()
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        if gladki:
            for p in me.polygons:
                p.use_smooth = True
        ob = bpy.data.objects.new(nazwa, me)
        kol.objects.link(ob)
        if mat is not None:
            ob.data.materials.append(mat)
        return ob


def baza_plaszczyzny(n):
    n = Vector(n).normalized()
    if abs(n.z) > 0.9:
        u = Vector((1, 0, 0))
    else:
        u = Vector((0, 0, 1)).cross(n).normalized()
        u = -u
    v = n.cross(u).normalized()
    return u, v, n


def rot_z_bazy(u, v, n):
    m = Matrix((u, v, n)).transposed()
    return m.to_euler()


def tekst(nazwa, s, loc, u, v, n, rozmiar, mat, kol, align_x='CENTER', align_y='CENTER', bold=False):
    cu = bpy.data.curves.new(nazwa, 'FONT')
    cu.body = s
    cu.font = font(bold)
    cu.font_bold = font(True)
    cu.size = rozmiar
    cu.align_x = align_x
    cu.align_y = align_y
    ob = bpy.data.objects.new(nazwa, cu)
    ob.location = Vector(loc)
    ob.rotation_euler = rot_z_bazy(Vector(u), Vector(v), Vector(n))
    if mat is not None:
        cu.materials.append(mat)
    kol.objects.link(ob)
    return ob


def pasek(s, p0, p1, n, szer):
    p0, p1, n = Vector(p0), Vector(p1), Vector(n).normalized()
    d = p1 - p0
    if d.length < 1e-6:
        return
    v = n.cross(d.normalized()).normalized() * szer / 2
    e = n * 0.0005
    s.quad([p0 - v + e, p1 - v + e, p1 + v + e, p0 + v + e])


def wymiar(s_lin, nazwa, p0, p1, n, przesun, etykieta, mat_txt, kol, rozmiar=0.09, szer=0.008, przedl=True, ticki=True):
    p0, p1, n = Vector(p0), Vector(p1), Vector(n).normalized()
    d = p1 - p0
    if d.length < 1e-6:
        return
    u = d.normalized()
    v_lin = n.cross(u).normalized()
    przes = v_lin * przesun
    a, b = p0 + przes, p1 + przes
    pasek(s_lin, a, b, n, szer)
    if przedl and abs(przesun) > 1e-4:
        kier = 1 if przesun > 0 else -1
        pasek(s_lin, p0 + v_lin * 0.02 * kier, a + v_lin * 0.04 * kier, n, szer * 0.6)
        pasek(s_lin, p1 + v_lin * 0.02 * kier, b + v_lin * 0.04 * kier, n, szer * 0.6)
    if ticki:
        t = (u + v_lin).normalized() * 0.035
        for q in (a, b):
            pasek(s_lin, q - t, q + t, n, szer * 1.6)
    if etykieta:
        tu, tv = u.copy(), v_lin.copy()
        if tu.x < -1e-6 or (abs(tu.x) < 1e-6 and tu.y < -1e-6) or (abs(tu.x) < 1e-6 and abs(tu.y) < 1e-6 and tu.z < 0):
            tu = -tu
        tv = n.cross(tu).normalized()
        if abs(n.z) < 0.5 and tv.z < 0:
            tu, tv = -tu, -tv
        if abs(n.z) < 0.5 and abs(tu.z) > 0.9 and tu.z < 0:
            tu = -tu
            tv = n.cross(tu).normalized()
        sr = (a + b) / 2 + tv * (rozmiar * 0.65)
        tekst(nazwa, etykieta, sr + n * 0.001, tu, tv, n, rozmiar, mat_txt, kol, 'CENTER', 'BOTTOM')
