import os
import typer
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

from ....domain.pattern import PATTERN_CATALOG
from ....domain.detection import DetectionReport
from ....application.scan_service import ScanService
from ..parsers.idris2_parser import RegexIdris2Parser
from ..detectors.idris2_detector import Idris2PatternDetector

app = typer.Typer(help="📐 DPX-Idris2: Architectural Pattern & Static Analysis Engine for Idris 2 & Dependent Types")
console = Console()


@app.command()
def version():
    """Print DPX-Idris2 version and engine info."""
    console.print(
        Panel(
            "[bold purple]📐 DPX-Idris2 v0.1.0[/bold purple]\n"
            "[white]Hexagonal DDD Static Analysis Engine for Idris 2 & Dependent Types[/white]\n"
            "[dim]https://github.com/bivex/DPX-Idris2[/dim]",
            title="Engine Info",
            border_style="purple",
        )
    )


@app.command()
def catalog():
    """Display the 34 supported architectural patterns and verification hazard catalog."""
    table = Table(
        title="📚 DPX-Idris2 Supported Pattern Catalog (34 Rules)",
        header_style="bold purple",
        border_style="dim",
    )
    table.add_column("Pattern Type", style="bold white")
    table.add_column("Category", style="green")
    table.add_column("Default Weight", justify="center", style="cyan")
    table.add_column("Description", style="dim")

    for p_type, meta in PATTERN_CATALOG.items():
        weight_str = f"{int(meta.default_weight * 100)}%"
        table.add_row(meta.pattern_type.value, meta.category.value, weight_str, meta.description)

    console.print(table)


@app.command()
def scan(
    paths: List[str] = typer.Argument(..., help="Path(s) to Idris 2 file(s) (.idr, .lidr) or directories"),
    html: Optional[str] = typer.Option(None, "--html", "-H", help="Path to export interactive HTML HUD report"),
    json_path: Optional[str] = typer.Option(None, "--json", "-J", help="Path to export findings JSON report"),
    markdown: Optional[str] = typer.Option(None, "--markdown", "-M", help="Path to export findings Markdown report"),
    sarif: Optional[str] = typer.Option(None, "--sarif", "-S", help="Path to export SARIF v2.1.0 report"),
):
    """Scan Idris 2 codebases for dependent type architectures, linear protocols, and proof hazards."""
    parser = RegexIdris2Parser()
    detector = Idris2PatternDetector()
    service = ScanService(parser=parser, detector=detector)

    with console.status("[bold purple]Scanning Idris 2 codebase for dependent type patterns...[/bold purple]"):
        report = service.scan_paths(
            paths=paths,
            html_out=html,
            json_out=json_path,
            md_out=markdown,
            sarif_out=sarif,
        )

    # Render summary table
    table = Table(
        title=f"📐 DPX-Idris2 Findings Summary ({report.total_detections} detected in {report.execution_time_seconds:.4f}s)",
        header_style="bold purple",
        border_style="purple",
    )
    table.add_column("#", justify="center", style="dim")
    table.add_column("Category", style="green")
    table.add_column("Pattern Type", style="bold white")
    table.add_column("Target Symbol", style="cyan")
    table.add_column("Confidence", justify="center", style="yellow")
    table.add_column("Location", style="dim")

    for idx, d in enumerate(report.detections, start=1):
        loc_str = f"{os.path.basename(d.location.file_path)}:{d.location.line_number}"
        conf_str = f"{d.confidence.percentage}%\n[{d.confidence.level.value}]"
        table.add_row(
            str(idx),
            escape(d.category.value),
            escape(d.pattern_type.value),
            escape(d.target_name),
            conf_str,
            escape(loc_str),
        )

    console.print(table)

    if html:
        console.print(f"[bold green]✔[/bold green] Interactive HTML HUD exported to: [purple]{html}[/purple]")
    if json_path:
        console.print(f"[bold green]✔[/bold green] JSON findings exported to: [purple]{json_path}[/purple]")
    if markdown:
        console.print(f"[bold green]✔[/bold green] Markdown report exported to: [purple]{markdown}[/purple]")
    if sarif:
        console.print(f"[bold green]✔[/bold green] SARIF file exported to: [purple]{sarif}[/purple]")


if __name__ == "__main__":
    app()
