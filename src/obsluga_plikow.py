import os
import platform
import subprocess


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


def otworz_plik(sciezka: str):
    """
    Otwiera wskazany plik w domyślnej aplikacji systemu operacyjnego.

    Funkcja automatycznie wykrywa system (Windows, macOS, Linux) i używa
    odpowiedniego polecenia systemowego (startfile, open, xdg-open),
    aby wyświetlić plik (np. PDF) użytkownikowi. Zamienia ścieżki względne
    na bezwzględne przed otwarciem.

    Args:
        sciezka (str): Ścieżka do pliku.

    Raises:
        ValueError: Gdy plik nie istnieje pod wskazaną ścieżką.
        ValueError: Gdy system operacyjny nie jest wspierany (inny niż Windows/macOS/Linux).
        ValueError: Gdy wystąpi błąd systemowy podczas próby uruchomienia aplikacji.
    """
    if not os.path.exists(sciezka):
        raise ValueError("Podana ścieżka nie istnieje")
    sciezka = os.path.abspath(sciezka)
    system_operacyjny = platform.system()
    try:
        if system_operacyjny == "Windows":
            os.startfile(sciezka)
        elif system_operacyjny == "Darwin":
            subprocess.call(('open', sciezka))
        elif system_operacyjny == "Linux":
            subprocess.call(('xdg-open', sciezka))
        else:
            raise ValueError(
                "Twój system operacyjny nie jest "
                "wspierany w trybie automatycznym"
                )
    except Exception as e:
        raise ValueError(f"Wystąpił błąd : {e}")
