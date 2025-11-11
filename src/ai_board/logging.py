from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel


console = Console()

def info(msg: str):
    console.print(f"[bold cyan][INFO][/bold cyan] {msg}")


def section(title: str):
    console.print(Panel.fit(title, title="AI Advisory Board", border_style="magenta"))