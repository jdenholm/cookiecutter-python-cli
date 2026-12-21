# cookiecutter-python-cli

A minimal Cookiecutter template for Python CLI applications built with `uv`, `uv_build`, and [Typer](https://typer.tiangolo.com/).

## Usage

Generate a new CLI project using `uvx`:

```bash
uvx cookiecutter .
```

Or from a remote repository:

```bash
uvx cookiecutter <repo-url>
```

Then enter the generated project directory, sync dependencies, and run the CLI:

```bash
cd <project_slug>
uv sync
uv run <cli_name> --help
uv run pytest
```

## Template Variables

| Variable | Default | Description |
| --- | --- | --- |
| `project_name` | `My CLI` | Human-readable project name |
| `project_slug` | derived from `project_name` | Directory and PyPI distribution name (kebab-case) |
| `package_name` | derived from `project_slug` | Python import package name (snake_case) |
| `cli_name` | derived from `project_slug` | Console script name in `[project.scripts]` |
| `description` | `A Python CLI built with Typer.` | Short project description |
| `author_name` | `Your Name` | Author name in `pyproject.toml` |
| `author_email` | `you@example.com` | Author email in `pyproject.toml` |
| `python_version` | `3.12` | Minimum Python version and `.python-version` pin |
| `docstring_style` | `numpy` | Ruff pydocstyle convention (`numpy`, `google`, or `pep257`) |
| `install_pre_commit` | `true` | Run `git init`, `uv sync`, and `uv run pre-commit install` after generation |

## Developing This Template

Install dev dependencies:

```bash
uv sync
```

Run checks and template tests:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest -v
```

Install and run pre-commit hooks:

```bash
uv run pre-commit install
uv run pre-commit run --all-files
```

## License

This template is licensed under the [MIT No Attribution (MIT-0)](LICENSE) license.
