from typer.testing import CliRunner

from {{ cookiecutter.package_name }}.cli import app

runner = CliRunner()


def test_hello_default() -> None:
    result = runner.invoke(app, [])
    assert result.exit_code == 0
    assert "Hello, world!" in result.output


def test_hello_custom_name() -> None:
    result = runner.invoke(app, ["Alice"])
    assert result.exit_code == 0
    assert "Hello, Alice!" in result.output
