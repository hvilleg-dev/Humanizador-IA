"""Detección de patrones y puntaje por cada 1000 palabras."""

from __future__ import annotations

import re
from bisect import bisect_right
from dataclasses import dataclass, field

from .catalog import Pattern, load_catalog

WORD_RE = re.compile(r"\w+(?:[-']\w+)*", re.UNICODE)
FENCE_RE = re.compile(r"^[ \t]*(?P<f>`{3,}|~{3,})[^\n]*$.*?(?:^[ \t]*(?P=f)[`~]*[ \t]*$|\Z)", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
URL_RE = re.compile(r"https?://\S+")

# En textos cortos un solo hallazgo dispararía el puntaje: por debajo de este
# número de palabras se divide entre MIN_WORDS en lugar del conteo real.
MIN_WORDS = 200

# Bandas del puntaje (peso por cada 1000 palabras).
# Cada banda: límite, nombre en español, nombre en portugués.
BANDS: tuple[tuple[float, str, str], ...] = (
    (8.0, "suena humano", "soa humano"),
    (20.0, "algunos tics", "alguns tiques"),
    (40.0, "se nota la IA", "dá para notar a IA"),
    (float("inf"), "suena a IA", "soa como IA"),
)


@dataclass(frozen=True)
class Finding:
    pattern: Pattern
    line: int
    column: int
    text: str

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.pattern.id,
            "category": self.pattern.category,
            "severity": self.pattern.severity,
            "line": self.line,
            "column": self.column,
            "text": self.text,
            "why": self.pattern.why,
            "better": self.pattern.better,
        }


@dataclass
class Report:
    lang: str
    words: int
    findings: list[Finding] = field(default_factory=list)

    @property
    def weight(self) -> int:
        return sum(f.pattern.severity for f in self.findings)

    @property
    def score(self) -> float:
        """Peso de los hallazgos por cada 1000 palabras (0 es lo mejor).

        El peso suma la severidad de cada hallazgo (1, 2 o 3). Los textos de menos
        de MIN_WORDS palabras se cuentan como si tuvieran MIN_WORDS.
        """
        if self.weight == 0:
            return 0.0
        return round(self.weight * 1000 / max(self.words, MIN_WORDS), 1)

    @property
    def band(self) -> tuple[str, str]:
        """Nombre de la banda en español y en portugués."""
        for limit, es, pt in BANDS:
            if self.score < limit:
                return es, pt
        return BANDS[-1][1], BANDS[-1][2]  # pragma: no cover

    def to_dict(self) -> dict[str, object]:
        return {
            "lang": self.lang,
            "words": self.words,
            "hits": len(self.findings),
            "weight": self.weight,
            "score_per_1000": self.score,
            "band": self.band[1] if self.lang.startswith("pt") else self.band[0],
            "findings": [f.to_dict() for f in self.findings],
        }


def _blank(match: re.Match[str]) -> str:
    # Conserva los saltos de línea para que las posiciones sigan valiendo.
    return re.sub(r"[^\n]", " ", match.group(0))


def mask_code(text: str) -> str:
    """Oculta bloques de código, código en línea y URLs sin mover las posiciones."""
    text = FENCE_RE.sub(_blank, text)
    text = INLINE_CODE_RE.sub(_blank, text)
    return URL_RE.sub(_blank, text)


def count_words(text: str) -> int:
    return len(WORD_RE.findall(text))


def _line_starts(text: str) -> list[int]:
    return [0, *(m.end() for m in re.finditer("\n", text))]


def _position(starts: list[int], offset: int) -> tuple[int, int]:
    line = bisect_right(starts, offset)
    return line, offset - starts[line - 1] + 1


def lint(text: str, lang: str = "es", patterns: tuple[Pattern, ...] | None = None) -> Report:
    """Analiza un texto y devuelve un informe con hallazgos ordenados por posición."""
    catalog = patterns if patterns is not None else load_catalog(lang)
    masked = mask_code(text)
    report = Report(lang=lang, words=count_words(masked))
    starts = _line_starts(masked)
    hits: list[tuple[int, Finding]] = []
    for pattern in catalog:
        for match in pattern.regex.finditer(masked):
            start = match.start()
            # Las regex que anclan al inicio de frase capturan el signo previo: sáltalo.
            snippet = match.group(0)
            stripped = snippet.lstrip(".!?¡¿ \t\n")
            start += len(snippet) - len(stripped)
            snippet = " ".join(stripped.split())
            if len(snippet) > 80:
                snippet = snippet[:77] + "..."
            line, column = _position(starts, start)
            hits.append((start, Finding(pattern, line, column, snippet)))
    hits.sort(key=lambda item: (item[0], item[1].pattern.id))
    report.findings = [f for _, f in hits]
    return report


def score_text(text: str, lang: str = "es") -> float:
    """Atajo: devuelve solo el puntaje por cada 1000 palabras."""
    return lint(text, lang).score
