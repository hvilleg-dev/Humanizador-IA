# AI Humanizer · Humanizador de IA (suena-humano)

**EN:** An open-source AI humanizer for Spanish and Portuguese: a style linter, a catalog of AI writing patterns and a Claude Code skill that make AI-written text sound human.

**ES:** Un humanizador de IA de código abierto para español y portugués: linter de estilo, catálogo de patrones de escritura de IA y skill de Claude Code para que el texto escrito con IA suene humano.

[![CI](https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia/actions/workflows/ci.yml/badge.svg)](https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![es-PE · es-MX · pt-BR](https://img.shields.io/badge/idiomas-es--PE%20%C2%B7%20es--MX%20%C2%B7%20pt--BR-orange)

![Demo: suena-humano scores a text before and after](docs/demo.gif)

[English](#english) · [Español](#español)

---

## English

`suena-humano` flags the tics that give away AI-generated Spanish and Portuguese ("En el mundo actual…", "Cabe destacar que…", "Sumerjámonos…", "¿El resultado?", spaced em dashes, emoji bullets, English calques) and tells you how to write it better. It ships 80+ patterns per variant, each with an example and an alternative, plus a score per 1000 words to measure before and after.

### Install (one line)

```bash
uv tool install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia
```

With pipx: `pipx install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia`. Without installing: `uvx --from git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia suena-humano check text.md`.

### Use

```bash
suena-humano check text.md                  # detects Spanish or Portuguese
suena-humano check text.md --lang es-PE     # Peruvian Spanish
suena-humano check text.md --format json    # for scripts and CI
suena-humano check docs/*.md --max-score 20 # fail CI if any file scores above 20
suena-humano compare before.md after.md     # before and after score
suena-humano catalog --lang pt-BR           # browse the catalog
suena-humano langs                          # available variants
```

Example with [examples/antes.md](examples/antes.md):

```text
examples/antes.md:3:1: [media] es-apertura-mundo-actual: «En el mundo actual»
examples/antes.md:3:87: [media] es-conector-cabe-destacar: «Cabe destacar que»
examples/antes.md:5:1: [fuerte] es-apertura-vamos-a-sumergirnos: «Sumerjámonos»
...
examples/antes.md: 97 palabras, 17 hallazgos, puntaje 175.0 por 1000 palabras (suena a IA / sounds like AI)

$ suena-humano compare examples/antes.md examples/despues.md
antes / before:    175.0 por 1000 palabras, 17 hallazgos (suena a IA)
después / after:     0.0 por 1000 palabras, 0 hallazgos (suena humano)
```

### Claude Code skill

```text
/plugin marketplace add hvilleg-dev/ai-humanizer-humanizador-ia
/plugin install suena-humano@ai-humanizer-humanizador-ia
```

Then ask, for example, "make this Spanish text for Peru sound less like AI". The skill scores the text, rewrites it with the catalog while keeping every fact, and reports the before and after score. To install it by hand, copy `claude-plugin/skills/suena-humano` into `~/.claude/skills/`.

### What it does and doesn't do

| Does | Doesn't |
| --- | --- |
| Flags filler, English calques, chatbot formatting and Spain-only words in Peruvian or Mexican text | Rewrite on its own: the CLI points and suggests; you or the skill rewrite |
| Scores per 1000 words for before/after comparison | Tell whether an AI wrote a text: it measures style, not authorship |
| Runs 100% locally, offline, no telemetry | Help you fool AI detectors or submit work where AI use is not allowed |
| Skips code blocks, inline code and URLs | Check grammar or spelling in general |
| Explains every pattern with an example and an alternative | Promise zero false positives; please report them |

### Scoring

Each finding weighs 1 (mild), 2 (medium) or 3 (strong). The score is total weight per 1000 words, with a 200-word floor so a single finding in a short text doesn't blow up the number. Bands: under 8 sounds human, under 20 a few tics, under 40 AI shows, 40 and up sounds like AI.

### Variants

| Code | Patterns | Notes |
| --- | --- | --- |
| `es` | 88 | Shared Spanish base |
| `es-PE` | 100 | Base + Spain-only forms that sound foreign in Peru (móvil, ordenador, vosotros…) |
| `es-MX` | 101 | Base + Spain-only forms that sound foreign in Mexico (zumo, aparcar, alquilar…) |
| `pt-BR` | 95 | Brazilian Portuguese, including gerundismo and European Portuguese forms |

Is your country missing? Open an "Add a pattern" or "New variant" issue, or send a PR: each pattern is an 8-line block in `src/suena_humano/catalogs/`. See [CONTRIBUTING.md](CONTRIBUTING.md).

### Privacy

Nothing leaves your machine: no runtime dependencies, no network calls, no telemetry.

---

## Español

`suena-humano` detecta los tics que delatan un texto generado por IA ("En el mundo actual…", "Cabe destacar que…", "Sumerjámonos…", "¿El resultado?", rayas con espacios, viñetas con emoji, calcos del inglés) y te dice cómo escribirlo mejor. Trae más de 80 patrones por variante, cada uno con ejemplo y alternativa, y un puntaje por cada 1000 palabras para medir el antes y el después.

### Instalar (una línea)

```bash
uv tool install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia
```

Con pipx: `pipx install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia`. Sin instalar nada: `uvx --from git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia suena-humano check texto.md`.

### Usar

```bash
suena-humano check texto.md                 # detecta el idioma solo
suena-humano check texto.md --lang es-PE    # español de Perú
suena-humano check texto.md --format json   # para scripts y CI
suena-humano check docs/*.md --max-score 20 # falla en CI si algún archivo pasa de 20
suena-humano compare antes.md despues.md    # puntaje antes y después
suena-humano catalog --lang pt-BR           # ver el catálogo
suena-humano langs                          # variantes disponibles
```

Ejemplo con [examples/antes.md](examples/antes.md):

```text
examples/antes.md:3:1: [media] es-apertura-mundo-actual: «En el mundo actual»
examples/antes.md:3:87: [media] es-conector-cabe-destacar: «Cabe destacar que»
examples/antes.md:5:1: [fuerte] es-apertura-vamos-a-sumergirnos: «Sumerjámonos»
...
examples/antes.md: 97 palabras, 17 hallazgos, puntaje 175.0 por 1000 palabras (suena a IA)

$ suena-humano compare examples/antes.md examples/despues.md
antes / before:    175.0 por 1000 palabras, 17 hallazgos (suena a IA)
después / after:     0.0 por 1000 palabras, 0 hallazgos (suena humano)
```

### Skill para Claude Code

En Claude Code:

```text
/plugin marketplace add hvilleg-dev/ai-humanizer-humanizador-ia
/plugin install suena-humano@ai-humanizer-humanizador-ia
```

Luego pide, por ejemplo, "humaniza este texto para Perú". La skill mide con el linter, reescribe siguiendo el catálogo sin cambiar los hechos y te muestra el puntaje antes y después. Si prefieres instalarla a mano, copia `claude-plugin/skills/suena-humano` en `~/.claude/skills/`.

### Qué hace y qué no hace

| Hace | No hace |
| --- | --- |
| Marca muletillas, calcos del inglés, formato de chatbot y palabras de España que suenan ajenas en Perú o México | No reescribe solo: el CLI señala y sugiere; la reescritura la haces tú o la skill |
| Da un puntaje por cada 1000 palabras para comparar antes y después | No dice si un texto lo escribió una IA: mide estilo, no autoría |
| Corre 100 % local, sin red y sin telemetría | No sirve para engañar detectores ni para presentar como propio un trabajo que lo prohíbe |
| Ignora bloques de código, código en línea y URLs | No juzga gramática ni ortografía en general (usa un corrector para eso) |
| Explica cada patrón con un ejemplo y una alternativa | No es infalible: hay falsos positivos, y para eso está la plantilla de issue |

### Cómo se calcula el puntaje

Cada hallazgo pesa según su severidad (1 leve, 2 media, 3 fuerte). El puntaje es la suma de pesos por cada 1000 palabras; los textos de menos de 200 palabras se cuentan como 200 para que un solo hallazgo no dispare el número. Bandas: menos de 8 "suena humano", menos de 20 "algunos tics", menos de 40 "se nota la IA", y desde 40 "suena a IA".

### Variantes

| Código | Patrones | Notas |
| --- | --- | --- |
| `es` | 88 | Base común del español |
| `es-PE` | 100 | Base + formas de España que en Perú suenan ajenas (móvil, ordenador, vosotros…) |
| `es-MX` | 101 | Base + formas de España que en México suenan ajenas (zumo, aparcar, alquilar…) |
| `pt-BR` | 95 | Portugués de Brasil, incluido el gerundismo y formas de Portugal |

¿Tu país no está? Abre un issue "Agrega un patrón de tu país" o "Nueva variante", o manda un PR: cada patrón es un bloque de 8 líneas en `src/suena_humano/catalogs/`. Ver [CONTRIBUTING.md](CONTRIBUTING.md).

### Privacidad

Nada sale de tu máquina. El paquete no tiene dependencias de ejecución, no hace llamadas de red y no tiene telemetría.

---

## Project / Proyecto

- [Resumen ejecutivo](docs/resumen-ejecutivo.md) · [Roadmap](docs/roadmap.md) · [Contexto del portafolio](docs/contexto-portafolio.md)
- [CHANGELOG](CHANGELOG.md) · [CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md)
- Inspirado por la idea de humanizers para inglés y chino; este repo es código y catálogo propios, no copia texto ni código de esos proyectos. / Inspired by English and Chinese humanizer projects; all code and patterns here are original.

Licencia / License: [MIT](LICENSE).
