import cmd
from rich.console import Console
from logika_aktow import MenadzerAktow


class InterfejsSejmowy(cmd.Cmd):
    def __init__(self):
        super().__init__()
        self.manager = MenadzerAktow()
        self.console = Console()
        self.numer_strony = 1
        self.prompt = '(Sejm) > '
