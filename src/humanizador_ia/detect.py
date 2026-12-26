"""Detección simple de idioma: español o portugués de Brasil."""

from __future__ import annotations

import re

_PT = re.compile(
    r"\b(?:não|você|vocês|também|são|uma|isso|isto|muito|então|os|do|dos|da|das|na|nas|ao|aos|em|um|com"
    r"|pelo|pela|mais|seu|sua|obrigad[oa]|é)\b|ção\b|ções\b|[ãõç]",
    re.IGNORECASE,
)
_ES = re.compile(
    r"\b(?:usted|ustedes|también|es|son|una|eso|esto|muy|entonces|el|los|las|del|al|un|con|pero|y|más|su)\b"
    r"|ción\b|ciones\b|[ñ¿¡]",
    re.IGNORECASE,
)


def guess_lang(text: str) -> str:
    """Devuelve 'pt-BR' si el texto parece portugués y 'es' en otro caso."""
    from .linter import mask_code

    plain = mask_code(text)
    pt = len(_PT.findall(plain))
    es = len(_ES.findall(plain))
    return "pt-BR" if pt > es else "es"
