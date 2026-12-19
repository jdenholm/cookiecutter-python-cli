import os
import subprocess
import tomllib
from pathlib import Path


def _clean_env() -> dict[str, str]:
    env = os.environ.copy()
    env.pop("VIRTUAL_ENV", None)
    return env


def _assert_no_unrendered_jinja(project_path: Path) -> None:
    for path in project_path.rglob("*"):
        if path.is_file() and ".venv" not in path.parts:
            content = path.read_text(encoding="utf-8")
            assert "{{" not in content, f"Unrendered '{{{{' in {path}"
            assert "}}" not in content, f"Unrendered '}}}}' in {path}"


def test_default_generation(cookies) -> None:
    result = cookies.bake()

    assert result.exit_code == 0
    assert result.exception is None
    assert result.project_path.name == "my-cli"
    assert (result.project_path / "pyproject.toml").is_file()
    assert (result.project_path / ".python-version").is_file()
    assert (result.project_path / ".gitignore").is_file()
    assert (result.project_path / "README.md").is_file()
    assert (result.project_path / "src" / "my_cli" / "__init__.py").is_file()
    assert (result.project_path / "src" / "my_cli" / "cli.py").is_file()
    assert (result.project_path / "src" / "my_cli" / "console.py").is_file()
    assert (result.project_path / "src" / "my_cli" / "__main__.py").is_file()
    assert (result.project_path / "tests" / "test_cli.py").is_file()

    _assert_no_unrendered_jinja(result.project_path)


def test_custom_context(cookies) -> None:
    result = cookies.bake(
        extra_context={
            "project_name": "Demo Tool",
            "cli_name": "demotool",
            "description": "A sample demo CLI.",
            "author_name": "Jane Doe",
            "author_email": "jane@example.com",
            "python_version": "3.12",
        }
    )

    assert result.exit_code == 0
    assert result.exception is None
    assert result.project_path.name == "demo-tool"
    assert (result.project_path / "src" / "demo_tool" / "cli.py").is_file()

    pyproject = tomllib.loads(
        (result.project_path / "pyproject.toml").read_text(encoding="utf-8")
    )
    assert pyproject["project"]["name"] == "demo-tool"
    assert pyproject["project"]["description"] == "A sample demo CLI."
    assert pyproject["project"]["authors"] == [
        {"name": "Jane Doe", "email": "jane@example.com"}
    ]
    assert pyproject["project"]["requires-python"] == ">=3.12"
    assert pyproject["project"]["dependencies"] == ["rich", "typer>=0.12"]
    assert pyproject["project"]["scripts"] == {"demotool": "demo_tool.cli:app"}
    assert pyproject["build-system"]["build-backend"] == "uv_build"
    assert pyproject["dependency-groups"]["dev"] == ["mypy", "pytest>=8", "ruff"]
    assert pyproject["tool"]["mypy"] == {
        "python_version": "3.12",
        "files": ["src", "tests"],
    }

    _assert_no_unrendered_jinja(result.project_path)


def test_generated_project_builds_and_runs(cookies) -> None:
    result = cookies.bake(
        extra_context={
            "project_name": "Smoke CLI",
            "cli_name": "smoke-cli",
        }
    )
    assert result.exit_code == 0
    assert result.exception is None

    project_path = result.project_path
    env = _clean_env()

    pytest_run = subprocess.run(
        ["uv", "run", "pytest"],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert pytest_run.returncode == 0, pytest_run.stdout + pytest_run.stderr

    help_run = subprocess.run(
        ["uv", "run", "smoke-cli", "--help"],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert help_run.returncode == 0, help_run.stdout + help_run.stderr
    assert "smoke-cli" in help_run.stdout

    greet_run = subprocess.run(
        ["uv", "run", "smoke-cli", "Alice"],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert greet_run.returncode == 0, greet_run.stdout + greet_run.stderr
    assert "Hello, Alice!" in greet_run.stdout

    module_run = subprocess.run(
        ["uv", "run", "python", "-m", "smoke_cli", "Bob"],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert module_run.returncode == 0, module_run.stdout + module_run.stderr
    assert "Hello, Bob!" in module_run.stdout

    ruff_check = subprocess.run(
        ["uv", "run", "ruff", "check", "."],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ruff_check.returncode == 0, ruff_check.stdout + ruff_check.stderr

    ruff_format = subprocess.run(
        ["uv", "run", "ruff", "format", "--check", "."],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ruff_format.returncode == 0, ruff_format.stdout + ruff_format.stderr

    mypy_run = subprocess.run(
        ["uv", "run", "mypy"],
        cwd=project_path,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert mypy_run.returncode == 0, mypy_run.stdout + mypy_run.stderr
