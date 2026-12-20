from meble import kuchnia, jadalnia, salon, sypialnia


def wszystkie():
    return kuchnia.obiekty() + jadalnia.obiekty() + salon.obiekty() + sypialnia.obiekty()
