import json, os, sys, urllib.request

KANALY = {'Diffuse': 'base_color', 'Rough': 'roughness', 'nor_gl': 'normal'}
TEKSTURY = ['herringbone_parquet', 'whitewashed_brick', 'painted_brick', 'walnut_veneer', 'white_oak_veneer',
            'wool_boucle', 'rough_linen', 'terrazzo_tiles', 'long_white_tiles', 'poly_wool_herringbone', 'marble_01']
UA = {'User-Agent': 'blender-interior-client'}


def pobierz(asset, cel, rozdz='2k'):
    with urllib.request.urlopen(urllib.request.Request(f'https://api.polyhaven.com/files/{asset}', headers=UA), timeout=30) as r:
        pliki = json.load(r)
    out = {}
    os.makedirs(os.path.join(cel, asset), exist_ok=True)
    for kanal, rola in KANALY.items():
        if kanal not in pliki:
            continue
        url = pliki[kanal][rozdz]['jpg']['url']
        sciezka = os.path.join(cel, asset, os.path.basename(url))
        if not os.path.exists(sciezka):
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(sciezka, 'wb') as f:
                f.write(r.read())
        out[rola] = os.path.abspath(sciezka)
    return out


if __name__ == '__main__':
    cel = sys.argv[1]
    wynik = {a: pobierz(a, cel) for a in TEKSTURY}
    json.dump(wynik, open(os.path.join(cel, 'tekstury.json'), 'w'), indent=1)
    print({a: sorted(v) for a, v in wynik.items()})
