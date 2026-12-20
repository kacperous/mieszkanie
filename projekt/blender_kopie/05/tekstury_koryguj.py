import sys
from PIL import Image, ImageEnhance, ImageStat


def koryguj(wej, wyj, jasnosc=1.0, nasycenie=1.0, gamma=1.0, dodaj=0):
    im = Image.open(wej).convert('RGB')
    if gamma != 1.0:
        im = im.point(lambda v: int(255 * (v / 255) ** gamma))
    im = ImageEnhance.Brightness(im).enhance(jasnosc)
    im = ImageEnhance.Color(im).enhance(nasycenie)
    if dodaj:
        im = im.point(lambda v: min(255, v + dodaj))
    im.save(wyj, quality=92)
    return [round(x) for x in ImageStat.Stat(im).mean]


if __name__ == '__main__':
    T = 'tekstury/'
    print(koryguj(T + 'herringbone_parquet/herringbone_parquet_diff_2k.jpg', T + 'herringbone_parquet/cieply_diff_2k.jpg', jasnosc=1.12, nasycenie=1.05, gamma=0.72))
    print(koryguj(T + 'herringbone_parquet/herringbone_parquet_rough_2k.jpg', T + 'herringbone_parquet/mat_rough_2k.jpg', dodaj=110))
    print(koryguj(T + 'walnut_veneer/walnut_veneer_diff_2k.jpg', T + 'walnut_veneer/ciemny_diff_2k.jpg', jasnosc=0.62, nasycenie=1.1, gamma=1.15))
    print(koryguj(T + 'whitewashed_brick/whitewashed_brick_diff_2k.jpg', T + 'whitewashed_brick/biala_diff_2k.jpg', jasnosc=1.35, nasycenie=0.35, gamma=0.8))
