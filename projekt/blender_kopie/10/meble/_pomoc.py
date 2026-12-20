from siatka import M


class Uklad:
    def __init__(self, m, orient, x0=0.0, y0=0.0):
        self.m, self.o, self.x0, self.y0 = m, orient, x0, y0

    def box(self, u0, u1, d0, d1, z0, z1):
        if self.o == '+y':
            return self.m.box(self.x0 + u0, self.x0 + u1, self.y0 + d0, self.y0 + d1, z0, z1)
        if self.o == '-y':
            return self.m.box(self.x0 + u0, self.x0 + u1, self.y0 - d1, self.y0 - d0, z0, z1)
        if self.o == '-x':
            return self.m.box(self.x0 - d1, self.x0 - d0, self.y0 + u0, self.y0 + u1, z0, z1)
        if self.o == '+x':
            return self.m.box(self.x0 + d0, self.x0 + d1, self.y0 + u0, self.y0 + u1, z0, z1)
        raise ValueError(self.o)

    def cyl(self, u, d, r, z0, z1, n=16):
        x, y = self.punkt(u, d)
        return self.m.cyl(x, y, r, z0, z1, n=n)

    def punkt(self, u, d):
        return {'+y': (self.x0 + u, self.y0 + d), '-y': (self.x0 + u, self.y0 - d),
                '-x': (self.x0 - d, self.y0 + u), '+x': (self.x0 + d, self.y0 + u)}[self.o]


def front_shaker(uf, ur, u0, u1, z0, z1, d, uchwyt='poziomy', ramka=0.055, szczelina=0.003):
    u0 += szczelina; u1 -= szczelina; z0 += szczelina; z1 -= szczelina
    uf.box(u0, u1, d, d + 0.016, z0, z1)
    r = min(ramka, (u1 - u0) / 4, (z1 - z0) / 4)
    uf.box(u0, u1, d + 0.016, d + 0.022, z0, z0 + r)
    uf.box(u0, u1, d + 0.016, d + 0.022, z1 - r, z1)
    uf.box(u0, u0 + r, d + 0.016, d + 0.022, z0 + r, z1 - r)
    uf.box(u1 - r, u1, d + 0.016, d + 0.022, z0 + r, z1 - r)
    if ur is None or uchwyt is None:
        return
    dd = d + 0.022
    if uchwyt == 'poziomy':
        dl = min(0.30, (u1 - u0) * 0.5); uc = (u0 + u1) / 2; zc = z1 - r / 2
        ur.box(uc - dl / 2, uc + dl / 2, dd + 0.025, dd + 0.037, zc - 0.006, zc + 0.006)
        ur.box(uc - dl / 2 + 0.01, uc - dl / 2 + 0.022, dd, dd + 0.025, zc - 0.005, zc + 0.005)
        ur.box(uc + dl / 2 - 0.022, uc + dl / 2 - 0.01, dd, dd + 0.025, zc - 0.005, zc + 0.005)
    else:
        uc = u1 - r / 2 if uchwyt.startswith('pionowy_p') else u0 + r / 2
        zc = z0 + 0.12 if uchwyt.endswith('dol') else (z0 + z1) / 2
        dl = 0.20
        ur.box(uc - 0.006, uc + 0.006, dd + 0.025, dd + 0.037, zc - dl / 2, zc + dl / 2)
        ur.box(uc - 0.005, uc + 0.005, dd, dd + 0.025, zc - dl / 2 + 0.01, zc - dl / 2 + 0.022)
        ur.box(uc - 0.005, uc + 0.005, dd, dd + 0.025, zc + dl / 2 - 0.022, zc + dl / 2 - 0.01)


def nogi(m, x0, x1, y0, y1, z0, z1, g=0.04, wciecie=0.03):
    for x, y in ((x0 + wciecie, y0 + wciecie), (x1 - wciecie - g, y0 + wciecie),
                 (x0 + wciecie, y1 - wciecie - g), (x1 - wciecie - g, y1 - wciecie - g)):
        m.box(x, x + g, y, y + g, z0, z1)
