"""Carga de catálogos TOML de patrones."""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass, field
from functools import cache
from importlib import resources

REQUIRED_FIELDS = ("id", "category", "severity", "pattern", "why", "example", "better")


class CatalogError(ValueError):
    """El catálogo está mal formado."""


@dataclass(frozen=True)
class Pattern:
    id: str
    lang: str
    category: str
    severity: int
    pattern: str
    why: str
    example: str
    better: str
    case_sensitive: bool = False
    regex: re.Pattern[str] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        flags = re.MULTILINE | (0 if self.case_sensitive else re.IGNORECASE)
        object.__setattr__(self, "regex", re.compile(self.pattern, flags))

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "lang": self.lang,
            "category": self.category,
            "severity": self.severity,
            "pattern": self.pattern,
            "why": self.why,
            "example": self.example,
            "better": self.better,
            "case_sensitive": self.case_sensitive,
        }


@cache
def _catalog_files() -> dict[str, str]:
    root = resources.files("humanizador_ia") / "catalogs"
    out: dict[str, str] = {}
    for entry in root.iterdir():
        if entry.name.endswith(".toml"):
            out[entry.name[: -len(".toml")]] = entry.read_text(encoding="utf-8")
    return out


def available_langs() -> list[str]:
    """Códigos de idioma o variante disponibles, por ejemplo es, es-PE, es-MX, pt-BR."""
    return sorted(_catalog_files())


def _parse(lang: str, text: str) -> tuple[list[str], list[Pattern]]:
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:  # pragma: no cover - cubierto por tests de catálogo
        raise CatalogError(f"{lang}: TOML inválido: {exc}") from exc
    meta = data.get("meta", {})
    extends = list(meta.get("extends", []))
    patterns: list[Pattern] = []
    for raw in data.get("patterns", []):
        missing = [f for f in REQUIRED_FIELDS if f not in raw]
        if missing:
            raise CatalogError(f"{lang}: patrón {raw.get('id', '?')} sin campos {missing}")
        severity = int(raw["severity"])
        if severity not in (1, 2, 3):
            raise CatalogError(f"{lang}: {raw['id']} tiene severity {severity}; usa 1, 2 o 3")
        try:
            pattern = Pattern(
                id=raw["id"],
                lang=lang,
                category=raw["category"],
                severity=severity,
                pattern=raw["pattern"],
                why=raw["why"],
                example=raw["example"],
                better=raw["better"],
                case_sensitive=bool(raw.get("case_sensitive", False)),
            )
        except re.error as exc:
            raise CatalogError(f"{lang}: {raw['id']} tiene una regex inválida: {exc}") from exc
        patterns.append(pattern)
    return extends, patterns


def load_catalog(lang: str = "es") -> tuple[Pattern, ...]:
    """Devuelve los patrones de un idioma, incluidos los que hereda (es-PE hereda de es)."""
    return _load(lang, ())


@cache
def _load(lang: str, chain: tuple[str, ...]) -> tuple[Pattern, ...]:
    if lang in chain:
        raise CatalogError(f"herencia circular entre catálogos: {' -> '.join((*chain, lang))}")
    files = _catalog_files()
    if lang not in files:
        raise CatalogError(f"idioma desconocido: {lang!r}; disponibles: {', '.join(sorted(files))}")
    extends, own = _parse(lang, files[lang])
    result: list[Pattern] = []
    for parent in extends:
        result.extend(_load(parent, (*chain, lang)))
    result.extend(own)
    seen: set[str] = set()
    for p in result:
        if p.id in seen:
            raise CatalogError(f"{lang}: id repetido {p.id}")
        seen.add(p.id)
    return tuple(result)
