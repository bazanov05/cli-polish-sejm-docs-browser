from interfejs import InterfejsSejmowy
from rich.console import Console


def main():
    console = Console()
    try:
        aplikacja = InterfejsSejmowy()
        aplikacja.intro = ""
        aplikacja.cmdloop()
    except KeyboardInterrupt:
        console.print("\n\nPrzerwano działanie programu.", style="bold red")
    except Exception as e:
        console.print(f"\nKrytyczny błąd aplikacji: {e}", style="bold red")


if __name__ == "__main__":
    main()
