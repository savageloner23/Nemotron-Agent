from rich.console import Console
from rich.prompt import Prompt

console = Console()


class CLI:

    def input(self):

        return Prompt.ask(
            "[bold cyan]You[/bold cyan]"
        )

    def output(self, text):

        console.print()

        console.print(
            "[bold green]Nemotron[/bold green]"
        )

        console.print(text)

        console.print()