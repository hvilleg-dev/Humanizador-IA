import json

from humanizador_ia.cli import catalog_markdown, main


def test_check_text(tmp_path, capsys):
    f = tmp_path / "a.md"
    f.write_text("Cabe destacar que el plazo vence hoy.", encoding="utf-8")
    assert main(["check", str(f), "--lang", "es"]) == 0
    out = capsys.readouterr().out
    assert "es-conector-cabe-destacar" in out
    assert "por 1000 palabras" in out


def test_check_json_and_max_score(tmp_path, capsys):
    f = tmp_path / "a.md"
    f.write_text("¡Claro! Espero que esta información te sea útil.", encoding="utf-8")
    assert main(["check", str(f), "--format", "json", "--max-score", "10"]) == 1
    data = json.loads(capsys.readouterr().out)
    assert data["lang"] == "es"
    assert data["hits"] >= 2


def test_compare(tmp_path, capsys):
    before = tmp_path / "antes.md"
    after = tmp_path / "despues.md"
    before.write_text("En el mundo actual, cabe destacar que todo cambia.", encoding="utf-8")
    after.write_text("Todo cambia.", encoding="utf-8")
    assert main(["compare", str(before), str(after), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["after"]["score_per_1000"] == 0
    assert data["delta"] < 0


def test_catalog_and_langs(capsys):
    assert main(["langs"]) == 0
    assert "pt-BR" in capsys.readouterr().out
    assert main(["catalog", "--lang", "es-PE", "--format", "json"]) == 0
    assert len(json.loads(capsys.readouterr().out)) >= 75


def test_missing_file(capsys):
    assert main(["check", "/no/existe.md"]) == 2
    assert "error" in capsys.readouterr().err


def test_skill_references_are_in_sync():
    from pathlib import Path

    ref = Path(__file__).parent.parent / "claude-plugin" / "skills" / "humanizador-ia" / "reference"
    from humanizador_ia import available_langs

    for lang in available_langs():
        path = ref / f"{lang}.md"
        assert path.read_text(encoding="utf-8") == catalog_markdown(lang), (
            f"{path} está desactualizado: corre `python scripts/gen_skill_refs.py`"
        )


def test_portuguese_output(tmp_path, capsys):
    f = tmp_path / "pt.md"
    f.write_text("Vou estar enviando o relatório amanhã. Espero que isso ajude!", encoding="utf-8")
    assert main(["check", str(f), "-q"]) == 0
    out = capsys.readouterr().out
    assert "ocorrências" in out and "por 1000 palavras" in out
    assert "[forte]" in out
    assert main(["check", str(f), "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["band"] == "dá para notar a IA"
