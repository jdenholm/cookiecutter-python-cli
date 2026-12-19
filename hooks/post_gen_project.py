"""Post-generation hook for setting up git and pre-commit hooks."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

INSTALL_PRE_COMMIT = "{{ cookiecutter.install_pre_commit }}".lower() in (
    "true",
    "1",
    "yes",
)


def _clean_env() -> dict[str, str]:
    env = os.environ.copy()
    env.pop("VIRTUAL_ENV", None)
    return env


def _run_step(cmd: list[str], env: dict[str, str]) -> bool:
    result = subprocess.run(cmd, env=env, check=False)
    if result.returncode != 0:
        print(
            f"Warning: '{' '.join(cmd)}' exited with status {result.returncode}.",
            file=sys.stderr,
        )
        return False
    return True


def main() -> None:
    """Initialize git, sync dependencies, and install pre-commit hooks."""
    if not INSTALL_PRE_COMMIT:
        return

    if shutil.which("git") is None:
        print(
            "Warning: 'git' not found; skipping git init and pre-commit install.",
            file=sys.stderr,
        )
        return

    if shutil.which("uv") is None:
        print(
            "Warning: 'uv' not found; skipping uv sync and pre-commit install.",
            file=sys.stderr,
        )
        return

    env = _clean_env()

    if not Path(".git").exists() and not _run_step(["git", "init", "-b", "dev"], env):
        return

    if not _run_step(["uv", "sync"], env):
        return

    _run_step(["uv", "run", "pre-commit", "install"], env)


if __name__ == "__main__":
    main()
