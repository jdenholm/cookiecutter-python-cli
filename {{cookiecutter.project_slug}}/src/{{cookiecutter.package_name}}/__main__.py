"""Module entry point for `python -m {{ cookiecutter.package_name }}`."""

from {{ cookiecutter.package_name }}.cli import app

if __name__ == "__main__":
    app()
