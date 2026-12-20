from meble import kuchnia, jadalnia, salon


def wszystkie():
    return kuchnia.obiekty() + jadalnia.obiekty() + salon.obiekty()
