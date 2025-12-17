import requests


PODSTAWOWY_URL = 'https://api.sejm.gov.pl/eli/acts/{kod}/{rok}'
PODSTAWOWE_KODY_WYDAWNICTWA = ['DU', 'MP']


def pobierz_liste_aktow(kod_wydawnictwa: str, rok: int):
    """
    Pobiera listę aktów prawnych z API Sejmu.

    Args:
        kod_wydawnictwa (str): 'DU' lub 'MP'.
        rok (int): Rok kalendarzowy.

    Returns:
        list: Lista słowników z danymi aktów.
    """
    dane_z_serwera = requests.get(PODSTAWOWY_URL.format(kod=kod_wydawnictwa, rok=rok))
    if dane_z_serwera.status_code == 200:
        return dane_z_serwera.json()
