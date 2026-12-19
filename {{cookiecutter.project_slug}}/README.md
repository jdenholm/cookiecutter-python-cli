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
