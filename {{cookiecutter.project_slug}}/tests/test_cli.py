"""Tests for the {{ cookiecutter.cli_name }} CLI."""

from typer.testing import CliRunner

from {{ cookiecutter.package_name }}.cli import app

runner = CliRunner()


def test_hello_default() -> None:
    """Greet the default name when no argument is provided."""
    result = runner.invoke(app, [])
    assert result.exit_code == 0
    assert "Hello, world!" in result.output


def test_hello_custom_name() -> None:
    """Greet the name passed as a positional argument."""
    result = runner.invoke(app, ["Alice"])
    assert result.exit_code == 0
    assert "Hello, Alice!" in result.output
