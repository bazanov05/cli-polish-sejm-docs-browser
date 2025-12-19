import requests


PODSTAWOWY_URL = 'https://api.sejm.gov.pl/eli/acts/{kod}/{rok}'
PODSTAWOWE_KODY_WYDAWNICTWA = ['DU', 'MP']
MIN_ROK = 1918


def _wykonaj_zapytanie(url: str):
    """
    Pomocnicza prywatna funkcja, która
    pobiera dane z API Sejmu w zależności od podanych argumentów.
    Args:
        url (str): link, na podstawie którego funkcja ma zwrócić dane

    Returns:
        list: Lista słowników z danymi aktów lub dane wybranego aktu

    Raises:
        ValueError: gdy API zwróci status 400 lub gdy zasób nie zostanie znaleziony (404).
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


def pobierz_liste_aktow(kod_wydawnictwa: str, rok: int):
    """
    Pobiera listę aktów prawnych z API Sejmu dla wybranego wydawnictwa i roku.
    Args:
        kod_wydawnictwa (str): 'DU' lub 'MP'.
        rok (int): Rok kalendarzowy.

    Returns:
        list: Lista słowników z danymi aktów.

    Raises:
        ValueError: gdy podano niepoprawny kod wydawnictwa lub rok,
                    gdy API zwróci status 400
                    lub gdy zasób nie zostanie znaleziony (404).
    """
    kod_wydawnictwa = kod_wydawnictwa.upper()
    if kod_wydawnictwa not in PODSTAWOWE_KODY_WYDAWNICTWA:
        raise ValueError(
                        f"Niepoprawny kod wydawnictwa: {kod_wydawnictwa}."
                        f"Dozwolone: {PODSTAWOWE_KODY_WYDAWNICTWA}"
                        )
    if rok < MIN_ROK:
        raise ValueError(f"Brak danych dla roku starszego niż {MIN_ROK}")
    url = PODSTAWOWY_URL.format(kod=kod_wydawnictwa, rok=rok)
    dane_z_serwera = _wykonaj_zapytanie(url)
    return dane_z_serwera
