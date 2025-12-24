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
