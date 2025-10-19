import typer
from rich import print  # optional nicer CLI output

# Initialize Typer app
app = typer.Typer(help="QueryAlias: Anonymize DB schemas and create SQL via LLMs")


@app.command()
def hello(name: str = "World"):
    """Simple test command."""
    print(f"[bold green]Hello, {name}![/bold green] 👋")


@app.command()
def version():
    """Show current app version."""
    print("[cyan]QueryAlias v0.1.0[/cyan]")


if __name__ == "__main__":
    app()
