import requests


PODSTAWOWY_URL = 'https://api.sejm.gov.pl/eli/acts/{kod}/{rok}'
PODSTAWOWE_KODY_WYDAWNICTWA = ['DU', 'MP']
MIN_ROK = 1918


def _wykonaj_zapytanie(url: str):
    """
    Pomocnicza prywatna funkcja, która
    pobiera dane z API Sejmu w zależności od podanych argumentów.
    """
    dane_z_serwera = requests.get(url)
    if dane_z_serwera.status_code == 200:
        return dane_z_serwera
    elif dane_z_serwera.status_code == 400:
        raise ValueError("Przesłano błędne żądanie (Status 400)")
    else:
        raise ValueError(
                        "Nie znaleziono zasobu lub błąd serwera"
                        f"(Status {dane_z_serwera.status_code})"
                        )


def _waliduj_wspolne_dane(kod_wydawnictwa: str, rok: int) -> str:
    """
    Pomocnicza prywatna funkcja, która sprawdza poprawność kodu i roku,
    zwracając kod wielkimi literami.
    """
    kod_wydawnictwa = kod_wydawnictwa.upper()
    if kod_wydawnictwa not in PODSTAWOWE_KODY_WYDAWNICTWA:
        raise ValueError(
                        f"Niepoprawny kod wydawnictwa: {kod_wydawnictwa}."
                        f"Dozwolone: {PODSTAWOWE_KODY_WYDAWNICTWA}"
                        )
    if rok < MIN_ROK:
        raise ValueError(f"Brak danych dla roku starszego niż {MIN_ROK}")
    return kod_wydawnictwa


def _waliduj_pozycje_aktu(pozycja: int) -> int:
    """
    Pomocnicza prywatna funkcja, która sprawdza poprawność pozycji aktu.
    """
    if pozycja <= 0:
        raise ValueError("Pozycja aktu powinna być liczbą dodatnią")
    return pozycja


def pobierz_liste_aktow(kod_wydawnictwa: str, rok: int) -> list:
    """
    Pobiera listę aktów prawnych z API Sejmu dla wybranego wydawnictwa i roku.
    Args:
        kod_wydawnictwa (str): 'DU' lub 'MP'.
        rok (int): Rok kalendarzowy.

    Returns:
        list: Lista słowników z danymi aktów.
    """
    kod_wydawnictwa = _waliduj_wspolne_dane(kod_wydawnictwa, rok)
    url = PODSTAWOWY_URL.format(kod=kod_wydawnictwa, rok=rok)
    return _wykonaj_zapytanie(url).json()


def pobierz_dane_aktu(kod_wydawnictwa: str, rok: int, pozycja: int) -> dict:
    """
    Pobiera tytuł, datę wydania i status dla wybranego aktu
    z API Sejmu.

    Args:
        kod_wydawnictwa (str): 'DU' lub 'MP'.
        rok (int): Rok kalendarzowy.
        pozycja (int): Pozycja aktu w wybranym roku.

    Returns:
        dict: zwraca słownik z tymi danymi.

    Raises:
        ValueError: gdy podano błędną pozycję aktu.
    """
    pozycja = _waliduj_pozycje_aktu(pozycja)
    kod_wydawnictwa = _waliduj_wspolne_dane(kod_wydawnictwa, rok)
    url = f"{PODSTAWOWY_URL.format(kod=kod_wydawnictwa, rok=rok)}/{pozycja}"
    dane_z_serwera = _wykonaj_zapytanie(url).json()
    return {
        'tytuł': dane_z_serwera.get('title', 'Brak tytułu'),
        'data wydania': dane_z_serwera.get('announcementDate', 'Brak daty'),
        'status': dane_z_serwera.get('status', 'Nieznany')
    }


def pobierz_plik_aktu(kod_wydawnictwa: str, rok: int, pozycja: int, sciezka: str) -> str:
    """
    Pobiera treść aktu prawnego w formacie PDF
    i zapisuje ją pod wskazaną ścieżką.

    Args:
        kod_wydawnictwa (str): 'DU' (Dziennik Ustaw) lub 'MP' (Monitor Polski).
        rok (int): Rok kalendarzowy wydania aktu.
        pozycja (int): Numer pozycji aktu.
        sciezka (str): Ścieżka docelowa, gdzie ma zostać zapisany PDF.

    Returns:
        str: Ścieżka do zapisanego pliku (potwierdzenie sukcesu).

    Raises:
        ValueError: Gdy podano pustą ścieżkę.
    """
    kod_wydawnictwa = _waliduj_wspolne_dane(kod_wydawnictwa, rok)
    pozycja = _waliduj_pozycje_aktu(pozycja)
    if not sciezka:
        raise ValueError("Ścieżka do pliku nie może być pusta")
    url = f"{PODSTAWOWY_URL.format(kod=kod_wydawnictwa, rok=rok)}/{pozycja}/text.pdf"
    dane_z_serwera = _wykonaj_zapytanie(url)
    with open(sciezka, "wb") as plik:
        plik.write(dane_z_serwera.content)
    return sciezka
