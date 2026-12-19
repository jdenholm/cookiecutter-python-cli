"""Command-line interface for {{ cookiecutter.cli_name }}."""

from typing import Annotated

import typer

from {{ cookiecutter.package_name }}.console import apply_typer_theme, console

apply_typer_theme()

app = typer.Typer(
    name="{{ cookiecutter.cli_name }}",
    help="{{ cookiecutter.description }}",
    rich_markup_mode="rich",
    pretty_exceptions_short=True,
    pretty_exceptions_show_locals=False,
)


@app.command(
    epilog="[#616e88]Example:[/] [bold #88c0d0]{{ cookiecutter.cli_name }} Alice[/]",
)
def hello(
    name: Annotated[
        str,
        typer.Argument(
            help="Name to greet.",
            rich_help_panel="Arguments",
        ),
    ] = "world",
) -> None:
    """Greet someone with [bold #88c0d0]style[/]."""
    console.print(f"[success]Hello, {name}![/]")


def main() -> None:
    """Run the Typer application."""
    app()
