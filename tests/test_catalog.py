"""Cada patrón del catálogo se valida con su propio ejemplo."""

import pytest

from humanizador_ia import available_langs, load_catalog

LANGS = available_langs()
ALL = [(lang, p) for lang in LANGS for p in load_catalog(lang) if p.lang == lang]


def test_expected_langs():
    assert {"es", "es-PE", "es-MX", "es-CO", "es-AR", "pt-BR"} <= set(LANGS)


@pytest.mark.parametrize("lang", ["es-PE", "es-MX", "es-CO", "es-AR", "pt-BR"])
def test_about_eighty_patterns_per_variant(lang):
    assert len(load_catalog(lang)) >= 75


@pytest.mark.parametrize("lang", LANGS)
def test_unique_ids(lang):
    ids = [p.id for p in load_catalog(lang)]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize(("lang", "pattern"), ALL, ids=[p.id for _, p in ALL])
def test_example_matches(lang, pattern):
    assert pattern.regex.search(pattern.example), f"{pattern.id}: el ejemplo no coincide"


@pytest.mark.parametrize(("lang", "pattern"), ALL, ids=[p.id for _, p in ALL])
def test_better_does_not_match(lang, pattern):
    assert not pattern.regex.search(pattern.better), f"{pattern.id}: la alternativa todavía coincide"


@pytest.mark.parametrize(("lang", "pattern"), ALL, ids=[p.id for _, p in ALL])
def test_fields_are_filled(lang, pattern):
    assert pattern.severity in (1, 2, 3)
    for name in ("category", "why", "example", "better"):
        assert getattr(pattern, name).strip(), f"{pattern.id}: {name} vacío"


def test_variants_inherit_base():
    base = {p.id for p in load_catalog("es")}
    for lang in ("es-PE", "es-MX", "es-CO", "es-AR"):
        assert base <= {p.id for p in load_catalog(lang)}


@pytest.mark.parametrize("lang", ["es-AR", "pt-BR"])
def test_no_slow_regexes_on_blank_lines(lang):
    import time

    from humanizador_ia import lint

    text = "\n" * 20000 + " \n" * 20000
    start = time.perf_counter()
    lint(text, lang)
    assert time.perf_counter() - start < 2.0


def test_large_text_is_fast():
    import time

    from humanizador_ia import lint

    text = "Cabe destacar que en el mundo actual todo cambia.\n" * 20000
    start = time.perf_counter()
    report = lint(text, "es")
    assert time.perf_counter() - start < 10.0
    assert report.findings[-1].line == 20000
