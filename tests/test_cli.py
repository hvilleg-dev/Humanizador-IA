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
    assert isinstance(data, list) and len(data) == 1
    assert data[0]["lang"] == "es"
    assert data[0]["hits"] >= 2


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
    assert json.loads(capsys.readouterr().out)[0]["band"] == "dá para notar a IA"


def test_help_has_no_foreign_words(capsys):
    import pytest

    for argv in (["--help"], ["check", "--help"], ["compare", "--help"], ["catalog", "--help"]):
        with pytest.raises(SystemExit):
            main(argv)
        out = capsys.readouterr().out
        for word in ("usage", "options", "show ", "positional", "arguments:"):
            assert word not in out, (argv, word)


def test_non_utf8_and_bom(tmp_path, capsys):
    bad = tmp_path / "latin1.txt"
    bad.write_bytes("Cabe destacar que está".encode("latin-1"))
    assert main(["check", str(bad)]) == 2
    assert "UTF-8" in capsys.readouterr().err
    bom = tmp_path / "bom.txt"
    bom.write_bytes("\ufeffCabe destacar que llueve.".encode())
    assert main(["check", str(bom), "-q", "--lang", "es"]) == 0
    assert ":1:1:" in capsys.readouterr().out


def test_glob_and_singular(tmp_path, capsys, monkeypatch):
    (tmp_path / "a.md").write_text("Cabe destacar que llueve.", encoding="utf-8")
    (tmp_path / "b.md").write_text("Hoy llueve en Lima.", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert main(["check", "*.md", "-q", "--lang", "es"]) == 0
    out = capsys.readouterr().out
    assert "a.md:" in out and "b.md:" in out
    assert "1 hallazgo," in out and "0 hallazgos" in out


def test_compare_text_and_catalog_markdown(tmp_path, capsys):
    before = tmp_path / "antes.md"
    after = tmp_path / "despues.md"
    before.write_text("Cabe destacar que todo cambia.", encoding="utf-8")
    after.write_text("Todo cambia.", encoding="utf-8")
    assert main(["compare", str(before), str(after)]) == 0
    assert "cambio:" in capsys.readouterr().out
    assert main(["catalog", "--lang", "pt-BR"]) == 0
    out = capsys.readouterr().out
    assert "padrões" in out and "Exemplo:" in out and "Ejemplo" not in out
