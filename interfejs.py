import cmd
from rich.console import Console
from rich.table import Table
from rich.text import Text
from logika_aktow import MenadzerAktow


class InterfejsSejmowy(cmd.Cmd):
    def __init__(self):
        super().__init__()
        self.manager = MenadzerAktow()
        self.console = Console()
        self.numer_strony = 1
        self.prompt = '(Sejm) > '

    def _wyswietl_tabele_wynikow(self):
        """
        Generuje i wyświetla sformatowaną tabelę
        z listą aktów dla bieżącej strony.
        """
        lista_aktow = self.manager.daj_strone(self.numer_strony)
        if not lista_aktow:
            self.console.print(Text("\nBrak wyników spełniających kryteria.",
                                    style="bold red"))
            self.console.print("Wpisz 'szukaj' (i wciśnij Enter), aby wrócić do pełnej listy.\n",
                               style="dim")
            return
        tabela_wynikow = Table(title="Wyniki wyszukiwania")
        tabela_wynikow.add_column("Lp.", justify='right', style="cyan")
        tabela_wynikow.add_column("Tytuł")
        tabela_wynikow.add_column("Rok", justify="center")
        tabela_wynikow.add_column("Status", justify="center")
        numer_porzadkowy = self.numer_strony * 10 - 9
        for akt in lista_aktow:
            status_aktu = akt.get('status', "Nieznany")
            kolor = "green" if status_aktu == "obowiązujący" else "red"
            status_tekst = Text(status_aktu, style=kolor)
            tabela_wynikow.add_row(
                str(numer_porzadkowy),
                akt['title'],
                str(akt['year']),
                status_tekst
            )
            numer_porzadkowy += 1
        self.console.print(tabela_wynikow)

    def do_zaladuj(self, arg: str):
        """
        Pobiera i wyświetla akty prawne dla podanego wydawnictwa i roku.

        Args:
            arg (str): Kod wydawnictwa i rok oddzielone spacją.
        """
        try:
            args = arg.split()
            if len(args) != 2:
                raise ValueError(
                    "Nieprawidłowy format komendy. "
                    "Użycie: zaladuj <KOD> <ROK> (np. 'zaladuj DU 2023')"
                    )
            kod, rok_str = args
            try:
                rok = int(rok_str)
            except ValueError:
                raise ValueError("Rok musi być liczbą całkowitą.")
            komunikat = "Pobieranie danych z Sejmu..."
            komunikat = Text(komunikat, "bold green")
            with self.console.status(komunikat):
                self.manager.zaladuj_dane(kod, rok)
            self.numer_strony = 1
            self.prompt = f"({kod.upper()}/{rok}) > "
            self._wyswietl_tabele_wynikow()
        except Exception as e:
            komunikat_bledu = f"Nie udało się pobrac danych z powodu błedu {e}"
            komunikat_bledu = Text(komunikat_bledu, "bold red")
            self.console.print(komunikat_bledu)

    def do_szukaj(self, fraza: str):
        """
        Filtruje listę aktów.

        Args:
            fraza (str): Fraza, według której filtrujemy akty.
        """
        self.manager.przefiltruj_dane(fraza)
        self.numer_strony = 1
        self._wyswietl_tabele_wynikow()

    def do_nastepna(self, arg):
        """
        Przechodzi do następnej strony wyników.
        """
        potencjalna_strona = self.numer_strony + 1
        dane_na_nowej_stronie = self.manager.daj_strone(potencjalna_strona)
        if not dane_na_nowej_stronie:
            self.console.print(Text("To jest ostatnia strona!",
                                    style="bold red"))
            return
        self.numer_strony = potencjalna_strona
        self._wyswietl_tabele_wynikow()

    def do_poprzednia(self, arg):
        """
        Wraca do poprzedniej strony wyników.
        """
        if self.numer_strony == 1:
            self.console.print(Text("To jest pierwsza strona!",
                                    style="bold red"))
            return
        self.numer_strony -= 1
        self._wyswietl_tabele_wynikow()

    def do_otworz(self, arg):
        """
        Pobiera i otwiera akt o wskazanym numerze.
        """
        try:
            indeks = int(arg)
        except ValueError:
            self.console.print(Text("Indeks musi być liczbą całkowitą!",
                                    style="bold red"))
            return
        try:
            self.console.print(Text(f"Pobieranie aktu nr {indeks}...",
                                    style="green"))
            self.manager.pobierz_i_otworz_plik(indeks)
        except IndexError:
            self.console.print(Text("Nie ma aktu o takim numerze na liście.",
                                    style="bold red"))
        except Exception as e:
            self.console.print(Text(f"Błąd podczas otwierania pliku: {e}",
                                    style="bold red"))

    def do_wyjdz(self, arg):
        """
        Kończy działanie programu.
        """
        self.console.print("Do widzenia!", style="bold blue")
        return True

    def default(self, line):
        """
        Reakcja na nieznaną komendę.
        """
        self.console.print(Text(f"Nieznana komenda: {line}", style="red"))
        self.console.print("Wpisz 'help', aby zobaczyć listę komend.",
                           style="dim")

    def do_obowiazujace(self, arg):
        """
        Filtruje listę, zostawiając tylko akty obowiązujące.
        """
        self.manager.filtruj_tylko_obowiazujace()
        self.numer_strony = 1
        self.console.print(Text("Zastosowano filtr: tylko obowiązujące",
                                style="bold green"))
        self._wyswietl_tabele_wynikow()

    def preloop(self):
        szerokosc = self.console.size.width
        miejsce_na_jeden_kolor = " " * szerokosc
        ILOSC_WIERSZY = 4
        for indeks in range(ILOSC_WIERSZY):
            self.console.print(miejsce_na_jeden_kolor, style="on white")
        for indeks in range(ILOSC_WIERSZY):
            self.console.print(miejsce_na_jeden_kolor, style="on red")
        self.console.print()
        powitanie_dla_aplikacji = Text("""
                Witaj w przeglądarce Aktów Prawnych!
                Wpisz 'help' lub '?', aby zobaczyć komendy.
                """, style="bold yellow")
        self.console.print(powitanie_dla_aplikacji, justify='center')
