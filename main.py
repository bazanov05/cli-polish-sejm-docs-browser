from interfejs import InterfejsSejmowy
from rich.console import Console
from rich.text import Text


def main():
    console = Console()
    powitanie_dla_aplikacji = Text("""
                Witaj w przeglądarce Aktów Prawnych!
                Wpisz 'help' lub '?', aby zobaczyć komendy.
                """, style="bold yellow")
    try:
        aplikacja = InterfejsSejmowy()
        console.print(powitanie_dla_aplikacji)
        aplikacja.intro = ""
        aplikacja.cmdloop()
    except KeyboardInterrupt:
        console.print("\n\nPrzerwano działanie programu.", style="bold red")
    except Exception as e:
        console.print(f"\nKrytyczny błąd aplikacji: {e}", style="bold red")


if __name__ == "__main__":
    main()
