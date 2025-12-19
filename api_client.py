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
        return dane_z_serwera.json()
    elif dane_z_serwera.status_code == 400:
        raise ValueError("Przesłano błędne żądanie (Status 400)")
    else:
        raise ValueError(
                        "Nie znaleziono zasobu lub błąd serwera"
                        f"(Status {dane_z_serwera.status_code})"
                        )


def _waliduj_wspolne_dane(kod_wydawnictwa: str, rok: int):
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


def pobierz_liste_aktow(kod_wydawnictwa: str, rok: int):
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
    return _wykonaj_zapytanie(url)
