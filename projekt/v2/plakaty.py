import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'obrazy')
os.makedirs(OUT, exist_ok=True)

KREM = (238, 228, 210)
PIASEK = (226, 205, 170)
TERAKOTA = (190, 92, 52)
MUSZTARDA = (219, 164, 60)
OLIWKA = (96, 110, 64)
BUTELKA = (36, 72, 56)
GRANAT = (32, 46, 82)
CZARNY = (28, 26, 24)
ROZ = (226, 160, 140)
NIEBIESKI = (110, 150, 180)


def papier(w, h, tlo):
    im = Image.new('RGB', (w, h), tlo)
    rnd = random.Random(w * 7 + h)
    px = im.load()
    for _ in range(w * h // 18):
        x, y = rnd.randrange(w), rnd.randrange(h)
        d = rnd.randint(-10, 10)
        r, g, b = px[x, y]
        px[x, y] = (max(0, min(255, r + d)), max(0, min(255, g + d)), max(0, min(255, b + d)))
    return im


def lisc(d, cx, cy, dl, szer, kat, kolor):
    pts = []
    for i in range(41):
        t = i / 40
        s = math.sin(math.pi * t) * szer * (1 + 0.25 * math.sin(t * 9))
        pts.append((t * dl, s))
    for i in range(40, -1, -1):
        t = i / 40
        s = -math.sin(math.pi * t) * szer * (1 + 0.25 * math.cos(t * 7))
        pts.append((t * dl, s))
    c, s_ = math.cos(kat), math.sin(kat)
    d.polygon([(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in pts], fill=kolor)


def matisse(nazwa, tlo, kolor, seed):
    w, h = 1200, 1600
    im = papier(w, h, tlo)
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    for _ in range(7):
        lisc(d, rnd.randint(250, 950), rnd.randint(300, 1300), rnd.randint(280, 520), rnd.randint(60, 120),
             rnd.uniform(0, math.pi * 2), kolor)
    im.filter(ImageFilter.SMOOTH).save(os.path.join(OUT, nazwa))


def bauhaus(nazwa, seed):
    w, h = 1200, 1600
    im = papier(w, h, KREM)
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    d.rectangle((0, 900, w, h), fill=PIASEK)
    d.ellipse((250, 280, 950, 980), fill=TERAKOTA)
    d.rectangle((150, 980, 1050, 1060), fill=CZARNY)
    d.pieslice((420, 1060, 980, 1620), 180, 360, fill=OLIWKA)
    d.ellipse((800, 160, 980, 340), fill=MUSZTARDA)
    for i in range(6):
        d.line((120 + i * 40, 1200, 120 + i * 40, 1480), fill=GRANAT, width=10)
    im.save(os.path.join(OUT, nazwa))


def slonce(nazwa):
    w, h = 1200, 1600
    im = papier(w, h, (234, 216, 186))
    d = ImageDraw.Draw(im)
    for i, k in enumerate((TERAKOTA, MUSZTARDA, ROZ, KREM)):
        r = 520 - i * 120
        d.ellipse((600 - r, 900 - r, 600 + r, 900 + r), fill=k)
    d.rectangle((0, 900, w, h), fill=BUTELKA)
    for i in range(8):
        d.line((0, 960 + i * 70, w, 960 + i * 70), fill=(48, 92, 72), width=8)
    im.save(os.path.join(OUT, nazwa))


def linie(nazwa):
    w, h = 1600, 1200
    im = papier(w, h, KREM)
    d = ImageDraw.Draw(im)
    for i in range(14):
        y = 160 + i * 64
        d.arc((200, y - 500, 1400, y + 500), 200, 340, fill=CZARNY, width=6)
    d.ellipse((1050, 150, 1300, 400), fill=TERAKOTA)
    im.save(os.path.join(OUT, nazwa))


def twarz(nazwa):
    w, h = 1200, 1600
    im = papier(w, h, (240, 234, 222))
    d = ImageDraw.Draw(im)
    pts = []
    for i in range(200):
        t = i / 199
        x = 600 + 260 * math.sin(t * math.pi * 2.1) * (1 - t * 0.3)
        y = 260 + t * 1100
        pts.append((x, y))
    d.line(pts, fill=CZARNY, width=9)
    d.arc((380, 500, 560, 600), 200, 340, fill=CZARNY, width=8)
    d.arc((640, 500, 820, 600), 200, 340, fill=CZARNY, width=8)
    d.ellipse((380, 900, 560, 1080), fill=ROZ)
    im.save(os.path.join(OUT, nazwa))


def gory(nazwa):
    w, h = 1600, 1200
    im = papier(w, h, (232, 222, 204))
    d = ImageDraw.Draw(im)
    d.ellipse((1100, 140, 1340, 380), fill=MUSZTARDA)
    d.polygon([(0, 1200), (420, 420), (900, 1200)], fill=OLIWKA)
    d.polygon([(500, 1200), (1000, 560), (1600, 1200)], fill=BUTELKA)
    d.polygon([(250, 1200), (700, 760), (1150, 1200)], fill=TERAKOTA)
    im.save(os.path.join(OUT, nazwa))


def ksiazki_tekstura(nazwa):
    w, h = 2048, 512
    im = Image.new('RGB', (w, h), (60, 50, 40))
    d = ImageDraw.Draw(im)
    rnd = random.Random(5)
    kol = [TERAKOTA, MUSZTARDA, OLIWKA, BUTELKA, GRANAT, KREM, CZARNY, ROZ, NIEBIESKI, PIASEK, (140, 60, 50), (200, 190, 170)]
    x = 0
    while x < w:
        sz = rnd.randint(22, 70)
        hh = rnd.randint(330, 500)
        k = rnd.choice(kol)
        d.rectangle((x, h - hh, x + sz - 2, h), fill=k)
        if rnd.random() < 0.6:
            d.rectangle((x + 4, h - hh + 30, x + sz - 6, h - hh + 44), fill=(225, 210, 170))
        x += sz
    im.save(os.path.join(OUT, nazwa))


if __name__ == '__main__':
    matisse('plakat_matisse_zielony.png', KREM, BUTELKA, 3)
    matisse('plakat_matisse_terakota.png', (232, 220, 200), TERAKOTA, 11)
    matisse('plakat_matisse_granat.png', KREM, GRANAT, 21)
    bauhaus('plakat_bauhaus.png', 1)
    slonce('plakat_slonce.png')
    linie('plakat_linie.png')
    twarz('plakat_twarz.png')
    gory('plakat_gory.png')
    ksiazki_tekstura('ksiazki.png')
    print(sorted(os.listdir(OUT)))
