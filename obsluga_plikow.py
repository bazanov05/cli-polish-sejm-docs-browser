import os


def zapisz_plik(sciezka, dane_binarne):
    if not sciezka:
        raise ValueError("Ścieżka do zapisu nie może być pusta")
    with open(sciezka, "wb") as plik:
        plik.write(dane_binarne)
