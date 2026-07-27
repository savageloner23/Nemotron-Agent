from rich.console import Console

console = Console()


class Status:

    def thinking(self):
        console.print("\n[cyan]Thinking...[/cyan]")

    def planning(self):
        console.print("[yellow]Planning task...[/yellow]")

    def show_goal(self, goal):
        console.print(f"[bold cyan]Goal:[/bold cyan] {goal}")

    def show_step(self, number, total, step):
        console.print(
            f"[green]Step {number}/{total}:[/green] {step}"
        )

    def searching(self):
        console.print("[blue]Searching project...[/blue]")

    def reading(self, file):
        console.print(
            f"[magenta]Reading:[/magenta] {file}"
        )

    def editing(self, file):
        console.print(
            f"[yellow]Editing:[/yellow] {file}"
        )

    def running(self):
        console.print(
            "[red]Running command...[/red]"
        )

    def finished(self):
        console.print(
            "[bold green]Done.[/bold green]\n"
        )