import random

# Funkcja do rzutów
def rzuty_kx(ilosc_kosci, typ_kosci, poziom_trudnosci, automatyczne_sukcesy, modyfikator, przerzuty, pech):
    wyniki = [random.randint(1, typ_kosci) + modyfikator for _ in range(ilosc_kosci)]
    sukcesy = sum(1 for wynik in wyniki if wynik >= poziom_trudnosci)
    
    if przerzuty:
        przerzuty_wyniki = [random.randint(1, typ_kosci) + modyfikator for wynik in wyniki if wynik >= (typ_kosci - 1)]
        sukcesy += len([wynik for wynik in przerzuty_wyniki if wynik >= poziom_trudnosci])
    
    if pech:
        # Logika pecha
        pass
    
    return {'sukcesy': sukcesy}
