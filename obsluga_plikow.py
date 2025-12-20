import os


def zapisz_plik(sciezka: str, dane_binarne: bytes) -> str:
    if not sciezka:
        raise ValueError("Ścieżka do zapisu nie może być pusta")
    katalog = os.path.dirname(sciezka)
    if katalog and not os.path.exists(katalog):
        try:
            os.mkdir(katalog)
        except OSError as e:
            raise ValueError(
                f"Nie udało się utworzyć"
                f"katalogu '{katalog}': {e}"
                )
    try:
        with open(sciezka, "wb") as plik:
            plik.write(dane_binarne)
        return sciezka
    except OSError as e:
        raise ValueError(f"Błąd systemu podczas zapisu pliku: {e}")
