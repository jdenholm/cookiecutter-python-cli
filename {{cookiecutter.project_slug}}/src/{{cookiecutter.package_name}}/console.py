"""Rich console configuration and Nord theme for {{ cookiecutter.cli_name }}."""

from rich.console import Console
from rich.theme import Theme
from typer import rich_utils

NORD_THEME = Theme(
    {
        "accent": "bold #88c0d0",
        "info": "#81a1c1",
        "success": "bold #a3be8c",
        "warning": "bold #ebcb8b",
        "error": "bold #bf616a",
        "muted": "#616e88",
        "heading": "bold #eceff4",
    }
)

console = Console(theme=NORD_THEME)
err_console = Console(stderr=True, theme=NORD_THEME)


def apply_typer_theme() -> None:
    """Apply the Nord palette to Typer's Rich help and error chrome."""
    rich_utils.STYLE_OPTION = "bold #88c0d0"
    rich_utils.STYLE_SWITCH = "bold #a3be8c"
    rich_utils.STYLE_NEGATIVE_OPTION = "bold #b48ead"
    rich_utils.STYLE_NEGATIVE_SWITCH = "bold #bf616a"
    rich_utils.STYLE_TYPES = "bold #ebcb8b"
    rich_utils.STYLE_TYPES_SEPARATOR = "#616e88"
    rich_utils.STYLE_USAGE = "bold #81a1c1"
    rich_utils.STYLE_USAGE_COMMAND = "bold #eceff4"
    rich_utils.STYLE_HELPTEXT_FIRST_LINE = "#eceff4"
    rich_utils.STYLE_HELPTEXT = "#d8dee9"
    rich_utils.STYLE_OPTION_DEFAULT = "#616e88"
    rich_utils.STYLE_OPTION_ENVVAR = "#ebcb8b"
    rich_utils.STYLE_REQUIRED_SHORT = "#bf616a"
    rich_utils.STYLE_REQUIRED_LONG = "#bf616a"
    rich_utils.STYLE_OPTIONS_PANEL_BORDER = "#5e81ac"
    rich_utils.STYLE_COMMANDS_PANEL_BORDER = "#5e81ac"
    rich_utils.STYLE_COMMANDS_TABLE_FIRST_COLUMN = "bold #88c0d0"
    rich_utils.STYLE_ERRORS_PANEL_BORDER = "#bf616a"
    rich_utils.STYLE_ERRORS_SUGGESTION = "#81a1c1"
    rich_utils.STYLE_ABORTED = "#bf616a"
    rich_utils.STYLE_DEPRECATED = "#d08770"
    rich_utils.STYLE_DEPRECATED_COMMAND = "#616e88"
