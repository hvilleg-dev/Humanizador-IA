# Humanizador IA: humanizador de IA gratis para español y portugués

**Español** · [Português](README.pt.md)

Humanizador IA es un humanizador de texto de IA gratis y de código abierto. Detecta los tics que dejan ChatGPT, Claude, Gemini y otras IA en textos en español y portugués, te dice cómo escribirlo mejor y puntúa el texto antes y después para que suene humano. Tiene variantes para Perú, México, Colombia, Argentina y Brasil, corre 100 % en tu computadora y trae una skill de Claude Code que reescribe el texto. Comando: `humanizador-ia`.

[![CI](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml/badge.svg)](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml)
![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![es-PE · es-MX · es-CO · es-AR · pt-BR](https://img.shields.io/badge/variantes-es--PE%20%C2%B7%20es--MX%20%C2%B7%20es--CO%20%C2%B7%20es--AR%20%C2%B7%20pt--BR-orange)

![Demostración de Humanizador IA: puntaje de un texto antes y después](docs/demo.gif)

Marca aperturas de relleno ("En el mundo actual…"), conectores inflados ("Cabe destacar que…"), metáforas gastadas ("Sumerjámonos…"), preguntas retóricas ("¿El resultado?"), rayas con espacios, viñetas con emoji, anglicismos y palabras de España en textos latinoamericanos. Trae entre 88 y 103 patrones por variante, cada uno con ejemplo y alternativa.

![Cómo funciona Humanizador IA: tu texto, detección del idioma, búsqueda de tics, hallazgos con puntaje y reescritura](docs/diagrama.svg)

## Empieza en un minuto

1. Instala [uv](https://docs.astral.sh/uv/getting-started/installation/), el instalador de Python que usa el proyecto. Solo se hace una vez.
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - macOS y Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
2. Instala Humanizador IA:

   ```bash
   uv tool install git+https://github.com/hvilleg-dev/Humanizador-IA
   ```

3. Guarda tu texto en un archivo, por ejemplo `texto.md`, y revísalo:

   ```bash
   humanizador-ia check texto.md
   ```

4. Corrige lo que marca, a mano o con la [skill de Claude Code](#humanizar-textos-con-claude-code-skill), y mide el cambio:

   ```bash
   humanizador-ia compare texto.md texto-nuevo.md
   ```

Con pipx: `pipx install git+https://github.com/hvilleg-dev/Humanizador-IA`. Sin instalar nada: `uvx --from git+https://github.com/hvilleg-dev/Humanizador-IA humanizador-ia check texto.md`.

## Cómo humanizar un texto en la terminal

```bash
humanizador-ia check texto.md                  # detecta por sí mismo si es español o portugués
humanizador-ia check texto.md --lang es-AR     # español de Argentina (voseo)
humanizador-ia check texto.md --format json    # para scripts y CI (siempre una lista)
humanizador-ia check docs/*.md --max-score 20  # falla en CI si algún archivo pasa de 20
humanizador-ia compare antes.md despues.md     # puntaje antes y después
humanizador-ia catalog --lang es-CO            # ver el catálogo
humanizador-ia langs                           # variantes disponibles
```

La salida sale en español o en portugués según el idioma del texto. Ejemplo con [examples/antes.md](examples/antes.md):

```text
$ humanizador-ia check examples/antes.md -q
examples/antes.md:1:2: [fuerte] es-chat-claro: «Claro!»
examples/antes.md:3:1: [media] es-apertura-mundo-actual: «En el mundo actual»
examples/antes.md:3:37: [media] es-vocab-papel-crucial: «juega un papel crucial»
...
examples/antes.md: 97 palabras, 17 hallazgos, puntaje 175.0 por 1000 palabras (suena a IA) [es]

$ humanizador-ia compare examples/antes.md examples/despues.md
antes:     175.0 por 1000 palabras, 17 hallazgos (suena a IA)
después:     0.0 por 1000 palabras, 0 hallazgos (suena humano)
cambio:   -175.0
```

## Así se ve

Cada hallazgo dice qué frase es, por qué suena a IA y cómo decirlo mejor:

![Salida de humanizador-ia check: cada tic con su línea, severidad, explicación y alternativa](docs/captura-hallazgos.png)

El mismo texto antes y después de reescribirlo, con lo que marca el linter resaltado:

![Texto de ejemplo antes (puntaje 175, suena a IA) y después (puntaje 0, suena humano)](docs/captura-antes-despues.png)

## Humanizar textos con Claude Code (skill)

En Claude Code:

```text
/plugin marketplace add hvilleg-dev/Humanizador-IA
/plugin install humanizador-ia@humanizador-ia
```

Luego pide, por ejemplo, "humaniza este texto para Colombia". La skill mide con el linter, reescribe siguiendo el catálogo sin cambiar los hechos y te muestra el puntaje antes y después. Para instalarla a mano, copia `claude-plugin/skills/humanizador-ia` en `~/.claude/skills/`.

## Qué hace y qué no hace

| Hace | No hace |
| --- | --- |
| Marca muletillas, anglicismos, formato de chatbot, tuteo en textos para Argentina y palabras de España que suenan ajenas en Latinoamérica | No reescribe solo: el linter señala y sugiere; la reescritura la haces tú o la skill |
| Da un puntaje por cada 1000 palabras para comparar antes y después | No dice si un texto lo escribió una IA: mide estilo, no autoría |
| El linter corre 100 % local, sin red y sin telemetría | No sirve para engañar detectores ni para presentar como propio un trabajo que lo prohíbe |
| Ignora bloques de código, código en línea y URLs | No revisa gramática ni ortografía en general (para eso, un corrector) |
| Explica cada patrón con un ejemplo y una alternativa | No es infalible: hay falsos positivos, y para eso está la plantilla de issue |

## Cómo se calcula el puntaje

Cada hallazgo pesa según su severidad (1 leve, 2 media, 3 fuerte). El puntaje es la suma de pesos por cada 1000 palabras; los textos de menos de 200 palabras se cuentan como 200 para que un solo hallazgo no dispare el número. Bandas: menos de 8 "suena humano", menos de 20 "algunos tics", menos de 40 "se nota la IA", y desde 40 "suena a IA".

## Variantes por país

| Código | Patrones | Qué agrega |
| --- | --- | --- |
| `es` | 88 | Base común del español |
| `es-PE` | 100 | Formas de España que en Perú suenan ajenas (móvil, ordenador, vosotros…) |
| `es-MX` | 101 | Formas de España que en México suenan ajenas (zumo, aparcar, alquilar…) |
| `es-CO` | 101 | Formas de España que en Colombia suenan ajenas (aparcar, camarero, billete de avión…) |
| `es-AR` | 103 | Tuteo en lugar de voseo (tienes, puedes, tú) y palabras de España (autobús, nevera, fresa…) |
| `pt-BR` | 95 | Portugués de Brasil, incluido el gerundismo y formas de Portugal |

¿Tu país no está? Abre un issue "Agrega un patrón de tu país" o "Nueva variante", o manda un PR: cada patrón es un bloque de 8 líneas en `src/humanizador_ia/catalogs/`. Ver [Cómo contribuir](CONTRIBUTING.md).

## Preguntas frecuentes

**¿Es gratis?** Sí. Es código abierto con licencia MIT.

**¿Sirve para engañar a los detectores de IA o a Turnitin?** No. Mide estilo, no autoría, y no está hecho para eso. Úsalo para que tus textos se lean mejor, no para ocultar cómo se escribieron donde eso está prohibido.

**¿Sube mi texto a internet?** El linter no: corre en tu computadora y no hace llamadas de red. Si usas la skill, el texto lo procesa Claude, como en cualquier conversación con Claude Code.

**¿Funciona con textos de ChatGPT, Gemini o Claude?** Sí. Los patrones vienen de tics comunes a todos esos modelos.

**¿Puedo usarlo en CI?** Sí: `humanizador-ia check docs/*.md --max-score 20` sale con código 1 si algún archivo pasa el límite.

## Privacidad

El linter no tiene dependencias de ejecución, no hace llamadas de red y no tiene telemetría.

## Proyecto

- [Resumen ejecutivo](docs/resumen-ejecutivo.md) · [Hoja de ruta](docs/roadmap.md) · [Registro de cambios](CHANGELOG.md)
- [Cómo contribuir](CONTRIBUTING.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Seguridad](SECURITY.md)
- Inspirado en la idea de [blader/humanizer](https://github.com/blader/humanizer); el código y el catálogo de este repo son propios y no copian texto ni código de ese proyecto.
- Proyecto independiente, sin afiliación con Anthropic. Claude y Claude Code son marcas de Anthropic.

Licencia: [MIT](LICENSE).
