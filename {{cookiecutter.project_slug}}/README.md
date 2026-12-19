# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Getting Started

Sync dependencies:

```bash
uv sync
```

Run the CLI:

```bash
uv run {{ cookiecutter.cli_name }} --help
uv run {{ cookiecutter.cli_name }} Alice
```

Or run as a Python module:

```bash
uv run python -m {{ cookiecutter.package_name }} --help
```

## Testing

```bash
uv run pytest
```

## Linting & Type Checking

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
```

## Pre-Commit Hooks

Pre-commit hooks are installed automatically during generation when `install_pre_commit` is enabled. To install or run them manually:

```bash
uv run pre-commit install
uv run pre-commit run --all-files
```
