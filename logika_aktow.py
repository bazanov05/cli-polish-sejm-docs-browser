from api_client import pobierz_liste_aktow, pobierz_plik_aktu
from api_client import pobierz_dane_aktu
from obsluga_plikow import zapisz_plik, otworz_plik


class MenedzerAktow:
    def __init__(self):
        self.wszystkie_akty = []
        self.przefiltrowane_akty = []

    def zaladuj_dane(self, kod_wydawnictwa: str, rok: int):
        self.wszystkie_akty = pobierz_liste_aktow(kod_wydawnictwa, rok)
        self.przefiltrowane_akty = self.wszystkie_akty.copy()

    def przefiltruj_dane(self, klucz_filtrowania: str):
        pass