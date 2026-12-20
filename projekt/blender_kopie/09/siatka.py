import math
from dataclasses import dataclass, field


class M:
    def __init__(self):
        self.v = []
        self.f = []

    def box(self, x0, x1, y0, y1, z0, z1):
        x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
        if x1 - x0 < 1e-4 or y1 - y0 < 1e-4 or z1 - z0 < 1e-4:
            return self
        b = len(self.v)
        for z in (z0, z1):
            for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
                self.v.append([round(x, 4), round(y, 4), round(z, 4)])
        self.f += [[b, b + 3, b + 2, b + 1], [b + 4, b + 5, b + 6, b + 7], [b, b + 1, b + 5, b + 4],
                   [b + 1, b + 2, b + 6, b + 5], [b + 2, b + 3, b + 7, b + 6], [b + 3, b, b + 4, b + 7]]
        return self

    def cyl(self, cx, cy, r, z0, z1, n=16, axis='z', ry=None):
        ry = r if ry is None else ry
        b = len(self.v)
        for a in (z0, z1):
            for i in range(n):
                t = 2 * math.pi * i / n
                u, w = cx + r * math.cos(t), cy + ry * math.sin(t)
                p = {'z': (u, w, a), 'x': (a, u, w), 'y': (u, a, w)}[axis]
                self.v.append([round(c, 4) for c in p])
        self.f.append([b + i for i in reversed(range(n))])
        self.f.append([b + n + i for i in range(n)])
        for i in range(n):
            j = (i + 1) % n
            self.f.append([b + i, b + j, b + n + j, b + n + i])
        return self

    def kula(self, cx, cy, cz, r, n=16, m=10, sz=1.0):
        b = len(self.v)
        for j in range(1, m):
            f = math.pi * j / m
            for i in range(n):
                t = 2 * math.pi * i / n
                self.v.append([round(cx + r * math.sin(f) * math.cos(t), 4), round(cy + r * math.sin(f) * math.sin(t), 4),
                               round(cz + sz * r * math.cos(f), 4)])
        gora, dol = len(self.v), len(self.v) + 1
        self.v.append([cx, cy, round(cz + sz * r, 4)]); self.v.append([cx, cy, round(cz - sz * r, 4)])
        for i in range(n):
            k = (i + 1) % n
            self.f.append([gora, b + i, b + k])
            self.f.append([dol, b + (m - 2) * n + k, b + (m - 2) * n + i])
            for j in range(m - 2):
                self.f.append([b + j * n + i, b + (j + 1) * n + i, b + (j + 1) * n + k, b + j * n + k])
        return self

    def poly(self, pts, z0, z1):
        n = len(pts)
        b = len(self.v)
        for z in (z0, z1):
            for x, y in pts:
                self.v.append([round(x, 4), round(y, 4), round(z, 4)])
        self.f.append([b + i for i in reversed(range(n))])
        self.f.append([b + n + i for i in range(n)])
        for i in range(n):
            j = (i + 1) % n
            self.f.append([b + i, b + j, b + n + j, b + n + i])
        return self

    def quad(self, p0, p1, p2, p3):
        b = len(self.v)
        self.v += [[round(c, 4) for c in p] for p in (p0, p1, p2, p3)]
        self.f.append([b, b + 1, b + 2, b + 3])
        return self

    def geometry(self):
        return {'kind': 'MESH', 'vertices': self.v, 'faces': self.f}

    def bbox(self):
        xs = [p[0] for p in self.v]; ys = [p[1] for p in self.v]; zs = [p[2] for p in self.v]
        return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))


@dataclass
class Mebel:
    nazwa: str
    pokoj: str
    czesci: dict = field(default_factory=dict)
    pelny: bool = True
    otwor_na_gniazdko: bool = False
    kolizja: bool = True
    na_scianie: bool = False

    def czesc(self, material):
        return self.czesci.setdefault(material, M())

    def bbox(self):
        bb = [m.bbox() for m in self.czesci.values() if m.v]
        return (min(b[0] for b in bb), max(b[1] for b in bb), min(b[2] for b in bb),
                max(b[3] for b in bb), min(b[4] for b in bb), max(b[5] for b in bb))
