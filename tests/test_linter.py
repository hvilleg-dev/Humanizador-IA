from humanizador_ia import lint, score_text
from humanizador_ia.detect import guess_lang
from humanizador_ia.linter import count_words, mask_code

AI_ES = (
    "¡Claro! En el mundo actual, la tecnología juega un papel crucial. "
    "Cabe destacar que no se trata de trabajar más, sino de trabajar mejor. "
    "Sumerjámonos en este fascinante mundo de la productividad. "
    "Espero que esta información te sea útil."
)
HUMAN_ES = (
    "Ayer cerramos el trimestre con 30 clientes nuevos. "
    "La mitad llegó por recomendación, así que vamos a pedir más reseñas en enero."
)
AI_PT = (
    "Claro! No mundo atual, a tecnologia desempenha um papel crucial. "
    "Vale destacar que não se trata de trabalhar mais, mas sim de trabalhar melhor. "
    "Vou estar enviando o relatório amanhã. Espero que isso ajude!"
)


def test_ai_text_scores_high():
    report = lint(AI_ES, "es")
    ids = {f.pattern.id for f in report.findings}
    assert {"es-chat-claro", "es-apertura-mundo-actual", "es-vocab-papel-crucial"} <= ids
    assert report.score > 30
    assert report.band[0] == "suena a IA"


def test_human_text_scores_low():
    assert score_text(HUMAN_ES, "es") == 0


def test_portuguese():
    report = lint(AI_PT, "pt-BR")
    ids = {f.pattern.id for f in report.findings}
    assert {"pt-chat-claro", "pt-calque-gerundismo", "pt-estrutura-nao-se-trata-de"} <= ids


def test_positions_are_one_based():
    report = lint("Hola.\nCabe destacar que sí.", "es")
    (finding,) = report.findings
    assert (finding.line, finding.column) == (2, 1)
    assert finding.text.lower().startswith("cabe destacar")


def test_code_and_urls_are_ignored():
    text = "Texto normal.\n```\nEn el mundo actual\n```\nVer `cabe destacar que` y https://x.y/en-el-mundo-actual"
    assert lint(text, "es").findings == []
    assert mask_code("a `b` c").count("b") == 0


def test_empty_text():
    report = lint("", "es")
    assert report.score == 0 and report.words == 0


def test_short_texts_use_a_floor():
    # Un hallazgo leve en una frase corta no debe sonar a IA.
    report = lint("Además, mañana llueve.", "es")
    assert report.weight == 1
    assert report.score == 5.0
    assert report.band[0] == "suena humano"


def test_word_count():
    assert count_words("Hola, ¿qué tal? Bien-bien.") == 4


def test_variant_flags_spain_words():
    assert any(f.pattern.id == "es-pe-movil" for f in lint("Descárgala en tu móvil.", "es-PE").findings)
    assert lint("Descárgala en tu móvil.", "es").findings == []


def test_argentina_flags_tuteo_not_voseo():
    ids = {f.pattern.id for f in lint("Si tienes tiempo, pasá por la oficina.", "es-AR").findings}
    assert "es-ar-tuteo" in ids
    assert lint("Si tenés tiempo, pasá por la oficina.", "es-AR").findings == []


def test_colombia_flags_spain_words():
    ids = {f.pattern.id for f in lint("Deja el coche en el aparcamiento.", "es-CO").findings}
    assert {"es-co-coche", "es-co-aparcar"} <= ids


def test_guess_lang():
    assert guess_lang(AI_PT) == "pt-BR"
    assert guess_lang(AI_ES) == "es"
    assert guess_lang("O livro está no carro e o carro está no estacionamento do prédio.") == "pt-BR"
    code = "El script copia los archivos.\n```bash\nfor f in *; do echo $f; done\n```\nLuego los revisa y los ordena."
    assert guess_lang(code) == "es"


def test_unclosed_and_indented_fences_are_masked():
    assert lint("Texto.\n  ```\n  Cabe destacar que\n  ```\n", "es").findings == []
    assert lint("Texto.\n```\nCabe destacar que nada\n", "es").findings == []
