from rich.console import Console
from rich.panel import Panel
from pyfiglet import Figlet

console = Console()


def show_banner():

    logo = Figlet(font="slant").renderText("Nemotron")

    console.print(
        Panel.fit(
            f"[cyan]{logo}[/cyan]\n"
            "[bold white]Autonomous AI Software Engineer[/bold white]\n"
            "Version 1.0",
            border_style="blue"
        )
    )