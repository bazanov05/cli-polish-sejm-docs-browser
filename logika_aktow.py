from api_client import pobierz_liste_aktow, pobierz_plik_aktu
from api_client import pobierz_dane_aktu
from obsluga_plikow import zapisz_plik, otworz_plik


class MenadzerAktow:
    def __init__(self):
        self.wszystkie_akty = []
        self.przefiltrowane_akty = []

    def zaladuj_dane(self, kod_wydawnictwa: str, rok: int):
        """
        Pobiera dane z API i resetuje obecne filtry.

        Args:
            kod_wydawnictwa (str): Kod publikatora (np. 'DU', 'MP').
            rok (int): Rok kalendarzowy do pobrania.
        """
        self.wszystkie_akty = pobierz_liste_aktow(kod_wydawnictwa, rok)
        self.przefiltrowane_akty = self.wszystkie_akty.copy()

    def przefiltruj_dane(self, klucz_filtrowania: str) -> list:
        """
        Filtruje akty po tytule (ignorując wielkość liter).
        Jeśli klucz jest pusty, przywraca pełną listę wyników.

        Args:
            klucz_filtrowania (str): Szukana fraza w tytule.

        Returns:
            list: Lista pasujących aktów
            (aktualizuje też self.przefiltrowane_akty).
        """
        if not klucz_filtrowania:
            self.przefiltrowane_akty = self.wszystkie_akty.copy()
            return self.przefiltrowane_akty
        klucz_filtrowania = klucz_filtrowania.lower()
        przefiltowane_akty = []
        for akt in self.wszystkie_akty:
            nazwa_aktu = akt["title"].lower()
            if klucz_filtrowania in nazwa_aktu:
                przefiltowane_akty.append(akt)
        self.przefiltrowane_akty = przefiltowane_akty
        return self.przefiltrowane_akty

    def filtruj_tylko_obowiazujace(self):
        """
        Filtruje obecne wyniki, zostawia tylko akty o statusie 'obowiązujący'.
        Metoda działa na liście `self.przefiltrowane_akty`, co pozwala
        łączyć ten filtr z wcześniejszym wyszukiwaniem po tytule.

        Returns:
            list: lista wyłącznie obowiązujących aktów prawnych.
        """
        obowiazujace_akty = []
        for akt in self.przefiltrowane_akty:
            status = akt.get('status', "Nieznany")
            status = status.lower()
            if status == "obowiązujący":
                obowiazujace_akty.append(akt)
        self.przefiltrowane_akty = obowiazujace_akty
        return self.przefiltrowane_akty

    def daj_strone(self, numer_strony: int, rozmiar_strony: int = 10) -> list:
        """
        Zwraca wycinek listy wyników dla podanej strony.

        Args:
            numer_strony (int): Numer strony (liczony od 1).
            rozmiar_strony (int): Ilość elementów na stronę.

        Returns:
            list: Lista aktów znajdujących się na wybranej stronie.

        Raises:
            ValueError: gdy podano błędny numer strony.
        """
        if numer_strony <= 0:
            raise ValueError("Numer strony musi być dodatni")
        indeks_startowy = (numer_strony - 1) * rozmiar_strony
        indeks_koncowy = indeks_startowy + rozmiar_strony
        return self.przefiltrowane_akty[indeks_startowy:indeks_koncowy]
