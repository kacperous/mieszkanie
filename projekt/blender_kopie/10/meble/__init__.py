from meble import kuchnia, jadalnia, salon, sypialnia, biuro, lazienka, przedpokoj


def wszystkie():
    return kuchnia.obiekty() + jadalnia.obiekty() + salon.obiekty() + sypialnia.obiekty() + biuro.obiekty() + lazienka.obiekty() + przedpokoj.obiekty()
