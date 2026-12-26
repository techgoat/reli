"""RELI CLI entrypoint."""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from .services.report_generator import generate_report
from .utils.logging import get_logger

app = typer.Typer(help="RELI — Real Estate Location Intelligence")
console = Console()
logger = get_logger()


@app.command()
def analyze(
    location: str = typer.Argument(..., help="City, State or full address"),
    lat: Optional[float] = typer.Option(None, "--lat", help="Latitude (optional, enables weather)"),
    lon: Optional[float] = typer.Option(None, "--lon", help="Longitude (optional, enables weather)"),
    output: str = typer.Option("reports", "--output", "-o", help="Directory for Markdown reports"),
) -> None:
    """Generate a location intelligence report."""
    console.print(Panel.fit(f"[bold cyan]RELI[/bold cyan] analyzing: [bold]{location}[/bold]", border_style="cyan"))

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task("Gathering intelligence...", total=None)
        try:
            report = generate_report(location, lat=lat, lon=lon)
            progress.update(task, description="Generating Markdown...")
        except Exception as exc:
            console.print(f"[red]Error:[/red] {exc}")
            raise typer.Exit(code=1)

    out_dir = Path(output)
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = "".join(c if c.isalnum() or c in "-_" else "_" for c in location.lower()).strip("_")
    md_path = out_dir / f"{slug}.md"

    md_content = report.to_markdown()
    md_path.write_text(md_content, encoding="utf-8")

    console.print(f"\n[green]✓ Report written to[/green] [bold]{md_path}[/bold]")
    console.print("\n[bold]Preview:[/bold]")
    console.print(md_content[:800] + ("..." if len(md_content) > 800 else ""))


if __name__ == "__main__":
    app()
