"""Interface languages. English text is the key, so a missing translation stays readable."""

from __future__ import annotations

from .i18n_tr import TURKISH

_language = "en"


def set_language(language: str) -> None:
    global _language
    _language = language


def t(text: str, **values) -> str:
    if _language == "tr":
        text = TURKISH.get(text, text)
    return text.format(**values) if values else text


def number(value: float, digits: int = 0) -> str:
    """Format a number with the separators of the interface language."""
    text = f"{value:,.{digits}f}"
    return text.translate(str.maketrans(",.", ".,")) if _language == "tr" else text


def size(value: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024:
            return f"{number(value, 0 if unit in ('B', 'KB') else 1)} {unit}"
        value /= 1024
    return f"{number(value, 1)} TB"
