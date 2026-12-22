"""Detección simple de idioma: español o portugués de Brasil."""

from __future__ import annotations

import re

_PT = re.compile(r"\b(não|você|ção|ções|também|é|são|uma|isso|está|muito|então)\b|ção\b|ões\b|ã", re.IGNORECASE)
_ES = re.compile(r"\b(no|usted|también|es|son|una|eso|está|muy|entonces|el|los|del|y)\b|ción\b|ñ", re.IGNORECASE)


def guess_lang(text: str) -> str:
    """Devuelve 'pt-BR' si el texto parece portugués y 'es' en otro caso."""
    pt = len(_PT.findall(text))
    es = len(_ES.findall(text))
    return "pt-BR" if pt > es else "es"
