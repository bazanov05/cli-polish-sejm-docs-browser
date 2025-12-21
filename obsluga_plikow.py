import os


def zapisz_plik(sciezka: str, dane_binarne: bytes) -> str:
    """
    Zapisuje przekazane dane binarne pod wskazana ścieżką.
    Jeśli katalog docelowy nie istnieje, funkcja spróbuje go utworzyć.

    Args:
        sciezka (str): Pełna lub względna ścieżka do pliku.
        dane_binarne (bytes): Zawartość pliku do zapisania.

    Returns:
        str: Ścieżka do zapisanego pliku (potwierdzenie sukcesu).

    Raises:
        ValueError: Gdy ścieżka jest pusta, brakuje uprawnień do zapisu,
                    nie można utworzyć katalogu lub wystąpił błąd dysku.
    """
    if not sciezka:
        raise ValueError("Ścieżka do zapisu nie może być pusta")
    katalog = os.path.dirname(sciezka)
    if katalog and not os.path.exists(katalog):
        try:
            os.makedirs(katalog)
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
