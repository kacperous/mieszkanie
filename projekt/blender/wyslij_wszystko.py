import sys
from bl import call
import meble
import swiatlo
import wykonczenie
from meble import kuchnia, jadalnia, salon, sypialnia, biuro, lazienka, przedpokoj
from wyslij import wyslij, nazwy_obiektow, lista_obiektow

GRUPY = {
    'Wykonczenie': wykonczenie.obiekty, 'Wyposazenie_Kuchnia': kuchnia.obiekty, 'Wyposazenie_Jadalnia': jadalnia.obiekty,
    'Wyposazenie_Salon': salon.obiekty, 'Wyposazenie_Sypialnia': sypialnia.obiekty, 'Wyposazenie_Biuro': biuro.obiekty,
    'Wyposazenie_Lazienka': lazienka.obiekty, 'Wyposazenie_Przedpokoj': przedpokoj.obiekty, 'Oswietlenie_lampy': swiatlo.obiekty,
}


def sprzatnij():
    aktualne = {n for f in GRUPY.values() for m in f() for n in nazwy_obiektow(m).values()}
    stare = [o['name'] for o in lista_obiektow() if any(c in GRUPY for c in o['collections']) and o['name'] not in aktualne]
    for n in stare:
        call('remove_scene_objects', object_names=[n], confirm_remove=True)
    return stare


if __name__ == '__main__':
    print('usunięte:', sprzatnij())
    for kol, f in GRUPY.items():
        if len(sys.argv) == 1 or kol in sys.argv[1:]:
            wyslij(f(), kol)
    swiatlo.wyslij_zrodla()
    print('ok')
