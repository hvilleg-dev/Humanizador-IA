"""Interfaz de línea de comandos de humanizador-ia."""

from __future__ import annotations

import argparse
import glob
import io
import json
import sys
from pathlib import Path
from typing import Any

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
        "hit": ("hallazgo", "hallazgos"),
        "summary": "{name}: {words} palabras, {hits}, puntaje {score} por 1000 palabras ({band}) [{lang}]",
        "before": "antes:  ",
        "after": "después:",
        "line": "{label}  {score:>6} por 1000 palabras, {hits} ({band})",
        "change": "cambio:   {delta:+}",
        "remaining": "  queda: {where} {id}: «{text}»",
        "too_high": "El puntaje {worst} supera el máximo {max}.",
    },
    "pt": {
        "severity": {1: "leve", 2: "média", 3: "forte"},
        "why": "por quê",
        "better": "melhor",
        "hit": ("ocorrência", "ocorrências"),
        "summary": "{name}: {words} palavras, {hits}, pontuação {score} por 1000 palavras ({band}) [{lang}]",
        "before": "antes: ",
        "after": "depois:",
        "line": "{label}  {score:>6} por 1000 palavras, {hits} ({band})",
        "change": "mudança: {delta:+}",
        "remaining": "  resta: {where} {id}: «{text}»",
        "too_high": "A pontuação {worst} passa do máximo {max}.",
    },
}


# argparse trae sus textos en otro idioma; aquí van en español y portugués.
ARGPARSE_TEXTS = {
    "usage: ": "uso: ",
    "positional arguments": "argumentos",
    "options": "opciones / opções",
    "optional arguments": "opciones / opções",
    "show this help message and exit": "muestra esta ayuda / mostra esta ajuda",
    "show program's version number and exit": "muestra la versión / mostra a versão",
    "the following arguments are required: %s": "faltan argumentos / faltam argumentos: %s",
    "invalid choice: %(value)r (choose from %(choices)s)": "valor inválido: %(value)r (opciones / opções: %(choices)s)",
    "invalid %(type)s value: %(value)r": "valor inválido: %(value)r",
    "unrecognized arguments: %s": "argumentos desconocidos / argumentos desconhecidos: %s",
    "expected one argument": "falta un valor / falta um valor",
    "argument %(argument_name)s: %(message)s": "argumento %(argument_name)s: %(message)s",
    "%(prog)s: error: %(message)s\n": "%(prog)s: error / erro: %(message)s\n",
}


class InputError(Exception):
    """No se pudo leer un archivo de entrada."""


def _ui(lang: str) -> tuple[dict[str, Any], int]:
    """Textos y posición de la banda (0 español, 1 portugués) para un idioma."""
    return (MESSAGES["pt"], 1) if lang.startswith("pt") else (MESSAGES["es"], 0)


def _hits(msg: dict[str, Any], n: int) -> str:
    one, many = msg["hit"]
    return f"{n} {one if n == 1 else many}"


def _read(path: str) -> str:
    """Lee UTF-8 (con o sin BOM) desde un archivo o desde stdin, sin depender de la consola."""
    try:
        data = sys.stdin.buffer.read() if path == "-" else Path(path).read_bytes()
    except FileNotFoundError:
        raise InputError(f"{path}: no existe / não existe") from None
    except IsADirectoryError:
        raise InputError(f"{path}: es una carpeta / é uma pasta") from None
    except PermissionError:
        raise InputError(f"{path}: sin permiso de lectura / sem permissão de leitura") from None
    except OSError as exc:
        raise InputError(f"{path}: no se pudo leer / não foi possível ler ({exc.strerror})") from None
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise InputError(f"{path}: no está en UTF-8 / não está em UTF-8") from None
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _expand(paths: list[str]) -> list[str]:
    """Expande comodines (*.md) en consolas que no lo hacen, como cmd o PowerShell."""
    out: list[str] = []
    for path in paths:
        if path != "-" and any(c in path for c in "*?[") and not Path(path).exists():
            matches = sorted(glob.glob(path, recursive=True))
            out.extend(matches or [path])
        else:
            out.append(path)
    return out


def _utf8_output() -> None:
    """Evita errores al escribir «» o emojis en consolas y tuberías de Windows."""
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            try:
                if stream.isatty():
                    stream.reconfigure(errors="replace")
                else:
                    stream.reconfigure(encoding="utf-8")
            except (ValueError, OSError):
                pass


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
            hits=_hits(msg, len(report.findings)),
            score=report.score,
            band=report.band[band],
            lang=report.lang,
        )
    )


def cmd_check(args: argparse.Namespace) -> int:
    worst = 0.0
    worst_lang = "es"
    payload = []
    for path in _expand(args.files):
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
        print(json.dumps(payload, ensure_ascii=False, indent=2))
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
                    "before_file": args.before,
                    "after_file": args.after,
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
            hits = _hits(msg, len(rep.findings))
            print(msg["line"].format(label=label, score=rep.score, hits=hits, band=rep.band[band]))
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
    pt = lang.startswith("pt")
    if pt:
        head = [
            f"# Catálogo do Humanizador IA: {lang}",
            "",
            f"{len(patterns)} padrões. Gravidade: 1 leve, 2 média, 3 forte.",
            f"Arquivo gerado com `humanizador-ia catalog --lang {lang}`; não edite à mão.",
            "",
        ]
        example, better = "Exemplo", "Melhor"
    else:
        head = [
            f"# Catálogo de Humanizador IA: {lang}",
            "",
            f"{len(patterns)} patrones. Severidad: 1 leve, 2 media, 3 fuerte.",
            f"Archivo generado con `humanizador-ia catalog --lang {lang}`; no lo edites a mano.",
            "",
        ]
        example, better = "Ejemplo", "Mejor"
    lines = head
    current = None
    for p in patterns:
        if p.category != current:
            current = p.category
            lines += [f"## {current}", ""]
        lines.append(f"- **{p.id}** ({p.severity}): {p.why}")
        lines.append(f"  - {example}: {p.example}")
        lines.append(f"  - {better}: {p.better}")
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
    parser.add_argument(
        "--version",
        action="version",
        version=f"humanizador-ia {__version__}",
        help="muestra la versión / mostra a versão",
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMANDO", title="comandos")

    langs = ["auto", *available_langs()]

    p_check = sub.add_parser("check", help="analiza archivos (o - para stdin) / analisa arquivos")
    lang_help = "idioma o variante; auto lo detecta / idioma ou variante; auto detecta"
    fmt_help = "formato de salida / formato de saída"
    p_check.add_argument("files", nargs="+", metavar="ARCHIVO", help="archivos o - para stdin / arquivos ou -")
    p_check.add_argument("--lang", "-l", default="auto", choices=langs, help=lang_help)
    p_check.add_argument("--format", "-f", default="text", choices=["text", "json"], help=fmt_help)
    p_check.add_argument("--quiet", "-q", action="store_true", help="sin explicaciones / sem explicações")
    p_check.add_argument(
        "--max-score",
        type=float,
        default=None,
        metavar="PUNTAJE",
        help="sale con código 1 si el puntaje lo supera / sai com código 1 acima desta pontuação",
    )
    p_check.set_defaults(func=cmd_check)

    p_cmp = sub.add_parser("compare", help="puntaje antes y después / pontuação antes e depois")
    p_cmp.add_argument("before", metavar="ANTES", help="texto original / texto original")
    p_cmp.add_argument("after", metavar="DESPUES", help="texto reescrito / texto reescrito")
    p_cmp.add_argument("--lang", "-l", default="auto", choices=langs, help=lang_help)
    p_cmp.add_argument("--format", "-f", default="text", choices=["text", "json"], help=fmt_help)
    p_cmp.set_defaults(func=cmd_compare)

    p_cat = sub.add_parser("catalog", help="muestra el catálogo / mostra o catálogo")
    p_cat.add_argument("--lang", "-l", default="es", choices=available_langs(), help="variante / variante")
    p_cat.add_argument("--format", "-f", default="md", choices=["md", "json"], help=fmt_help)
    p_cat.set_defaults(func=cmd_catalog)

    p_langs = sub.add_parser("langs", help="idiomas disponibles / idiomas disponíveis")
    p_langs.set_defaults(func=cmd_langs)
    return parser


def main(argv: list[str] | None = None) -> int:
    _utf8_output()
    argparse._ = lambda text: ARGPARSE_TEXTS.get(text, text)  # type: ignore[attr-defined]
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (InputError, CatalogError) as exc:
        print(f"error / erro: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
