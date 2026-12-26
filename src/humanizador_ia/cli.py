"""Interfaz de línea de comandos de humanizador-ia."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .catalog import CatalogError, available_langs, load_catalog
from .detect import guess_lang
from .linter import Report, lint

# Textos de la interfaz: la salida sigue el idioma del texto analizado.
MESSAGES = {
    "es": {
        "severity": {1: "leve", 2: "media", 3: "fuerte"},
        "why": "por qué",
        "better": "mejor",
        "summary": "{name}: {words} palabras, {hits} hallazgos, puntaje {score} por 1000 palabras ({band}) [{lang}]",
        "before": "antes:  ",
        "after": "después:",
        "line": "{label}  {score:>6} por 1000 palabras, {hits} hallazgos ({band})",
        "change": "cambio:   {delta:+}",
        "remaining": "  queda: {where} {id}: «{text}»",
        "too_high": "El puntaje {worst} supera el máximo {max}.",
    },
    "pt": {
        "severity": {1: "leve", 2: "média", 3: "forte"},
        "why": "por quê",
        "better": "melhor",
        "summary": (
            "{name}: {words} palavras, {hits} ocorrências, pontuação {score} por 1000 palavras ({band}) [{lang}]"
        ),
        "before": "antes: ",
        "after": "depois:",
        "line": "{label}  {score:>6} por 1000 palavras, {hits} ocorrências ({band})",
        "change": "mudança: {delta:+}",
        "remaining": "  resta: {where} {id}: «{text}»",
        "too_high": "A pontuação {worst} passa do máximo {max}.",
    },
}


def _ui(lang: str) -> tuple[dict, int]:
    """Textos y posición de la banda (0 español, 1 portugués) para un idioma."""
    return (MESSAGES["pt"], 1) if lang.startswith("pt") else (MESSAGES["es"], 0)


def _read(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def _resolve_lang(lang: str, text: str) -> str:
    return guess_lang(text) if lang == "auto" else lang


def _print_report(name: str, report: Report, show_hints: bool) -> None:
    msg, band = _ui(report.lang)
    for f in report.findings:
        sev = msg["severity"][f.pattern.severity]
        print(f"{name}:{f.line}:{f.column}: [{sev}] {f.pattern.id}: «{f.text}»")
        if show_hints:
            print(f"    {msg['why']}: {f.pattern.why}")
            print(f"    {msg['better']}: {f.pattern.better}")
    print(
        msg["summary"].format(
            name=name,
            words=report.words,
            hits=len(report.findings),
            score=report.score,
            band=report.band[band],
            lang=report.lang,
        )
    )


def cmd_check(args: argparse.Namespace) -> int:
    worst = 0.0
    worst_lang = "es"
    payload = []
    for path in args.files:
        text = _read(path)
        lang = _resolve_lang(args.lang, text)
        report = lint(text, lang)
        if report.score >= worst:
            worst, worst_lang = report.score, lang
        if args.format == "json":
            payload.append({"file": path, **report.to_dict()})
        else:
            _print_report(path, report, show_hints=not args.quiet)
    if args.format == "json":
        print(json.dumps(payload if len(payload) != 1 else payload[0], ensure_ascii=False, indent=2))
    if args.max_score is not None and worst > args.max_score:
        print(_ui(worst_lang)[0]["too_high"].format(worst=worst, max=args.max_score), file=sys.stderr)
        return 1
    return 0


def cmd_compare(args: argparse.Namespace) -> int:
    before_text = _read(args.before)
    after_text = _read(args.after)
    lang = _resolve_lang(args.lang, before_text)
    before = lint(before_text, lang)
    after = lint(after_text, lang)
    delta = round(after.score - before.score, 1)
    if args.format == "json":
        print(
            json.dumps(
                {
                    "lang": lang,
                    "before": {k: v for k, v in before.to_dict().items() if k != "findings"},
                    "after": {k: v for k, v in after.to_dict().items() if k != "findings"},
                    "delta": delta,
                    "remaining": [f.to_dict() for f in after.findings],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        msg, band = _ui(lang)
        for label, rep in ((msg["before"], before), (msg["after"], after)):
            print(msg["line"].format(label=label, score=rep.score, hits=len(rep.findings), band=rep.band[band]))
        print(msg["change"].format(delta=delta))
        for f in after.findings:
            where = f"{args.after}:{f.line}:{f.column}"
            print(msg["remaining"].format(where=where, id=f.pattern.id, text=f.text))
    return 0


def cmd_catalog(args: argparse.Namespace) -> int:
    patterns = load_catalog(args.lang)
    if args.format == "json":
        print(json.dumps([p.to_dict() for p in patterns], ensure_ascii=False, indent=2))
        return 0
    print(catalog_markdown(args.lang))
    return 0


def catalog_markdown(lang: str) -> str:
    """Catálogo en Markdown; lo usa la skill de Claude Code como referencia."""
    patterns = load_catalog(lang)
    lines = [
        f"# Catálogo de Humanizador IA: {lang}",
        "",
        f"{len(patterns)} patrones. Severidad: 1 leve, 2 media, 3 fuerte.",
        "Archivo generado con `humanizador-ia catalog --lang " + lang + "`; no lo edites a mano.",
        "",
    ]
    current = None
    for p in patterns:
        if p.category != current:
            current = p.category
            lines += [f"## {current}", ""]
        lines.append(f"- **{p.id}** ({p.severity}): {p.why}")
        lines.append(f"  - Ejemplo: {p.example}")
        lines.append(f"  - Mejor: {p.better}")
    return "\n".join(lines) + "\n"


def cmd_langs(_: argparse.Namespace) -> int:
    for lang in available_langs():
        print(f"{lang}\t{len(load_catalog(lang))} patrones")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="humanizador-ia",
        description="Editor de estilo: detecta tics de texto generado por IA en español y portugués. "
        "/ Editor de estilo: detecta tiques de texto gerado por IA em espanhol e português.",
    )
    parser.add_argument("--version", action="version", version=f"humanizador-ia {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    langs = ["auto", *available_langs()]

    p_check = sub.add_parser("check", help="analiza archivos (o - para stdin) / analisa arquivos")
    p_check.add_argument("files", nargs="+")
    p_check.add_argument("--lang", "-l", default="auto", choices=langs)
    p_check.add_argument("--format", "-f", default="text", choices=["text", "json"])
    p_check.add_argument("--quiet", "-q", action="store_true", help="sin explicaciones / sem explicações")
    p_check.add_argument(
        "--max-score",
        type=float,
        default=None,
        help="sale con código 1 si el puntaje lo supera / sai com código 1 acima desta pontuação",
    )
    p_check.set_defaults(func=cmd_check)

    p_cmp = sub.add_parser("compare", help="puntaje antes y después / pontuação antes e depois")
    p_cmp.add_argument("before")
    p_cmp.add_argument("after")
    p_cmp.add_argument("--lang", "-l", default="auto", choices=langs)
    p_cmp.add_argument("--format", "-f", default="text", choices=["text", "json"])
    p_cmp.set_defaults(func=cmd_compare)

    p_cat = sub.add_parser("catalog", help="muestra el catálogo / mostra o catálogo")
    p_cat.add_argument("--lang", "-l", default="es", choices=available_langs())
    p_cat.add_argument("--format", "-f", default="md", choices=["md", "json"])
    p_cat.set_defaults(func=cmd_catalog)

    p_langs = sub.add_parser("langs", help="idiomas disponibles / idiomas disponíveis")
    p_langs.set_defaults(func=cmd_langs)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (OSError, CatalogError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
