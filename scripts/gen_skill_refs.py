"""Regenera los catálogos en Markdown que lee la skill de Claude Code."""

from pathlib import Path

from humanizador_ia import available_langs
from humanizador_ia.cli import catalog_markdown

OUT = Path(__file__).resolve().parent.parent / "claude-plugin" / "skills" / "humanizador-ia" / "reference"

for lang in available_langs():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{lang}.md").write_text(catalog_markdown(lang), encoding="utf-8", newline="\n")
    print(f"escrito {OUT / (lang + '.md')}")
