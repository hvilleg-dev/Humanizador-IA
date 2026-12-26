"""humanizador-ia: editor de estilo que detecta tics de texto generado por IA en español y portugués."""

from .catalog import Pattern, available_langs, load_catalog
from .linter import Finding, Report, lint, score_text

__version__ = "0.1.0"

__all__ = [
    "Finding",
    "Pattern",
    "Report",
    "__version__",
    "available_langs",
    "lint",
    "load_catalog",
    "score_text",
]
