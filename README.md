# Humanizador IA

**Español** · [Português](README.pt.md)

Humanizador IA es un humanizador de IA de código abierto para español y portugués: linter de estilo, catálogo de patrones de escritura de IA y skill de Claude Code para que el texto escrito con IA suene humano. Cubre Perú, México, Colombia, Argentina y Brasil. Su comando es `humanizador-ia`.

[![CI](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml/badge.svg)](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml)
![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![es-PE · es-MX · es-CO · es-AR · pt-BR](https://img.shields.io/badge/variantes-es--PE%20%C2%B7%20es--MX%20%C2%B7%20es--CO%20%C2%B7%20es--AR%20%C2%B7%20pt--BR-orange)

![Demostración de Humanizador IA: puntaje de un texto antes y después](docs/demo.gif)

`humanizador-ia` detecta los tics que delatan un texto generado por IA ("En el mundo actual…", "Cabe destacar que…", "Sumerjámonos…", "¿El resultado?", rayas con espacios, viñetas con emoji, anglicismos, palabras de España en textos latinoamericanos) y te dice cómo escribirlo mejor. Trae unos 100 patrones por variante, cada uno con ejemplo y alternativa, y un puntaje por cada 1000 palabras para medir el antes y el después.

### Instalar (una línea)

```bash
uv tool install git+https://github.com/hvilleg-dev/Humanizador-IA
```

Con pipx: `pipx install git+https://github.com/hvilleg-dev/Humanizador-IA`. Sin instalar nada: `uvx --from git+https://github.com/hvilleg-dev/Humanizador-IA humanizador-ia check texto.md`.

### Usar

```bash
humanizador-ia check texto.md                  # detecta solo si es español o portugués
humanizador-ia check texto.md --lang es-AR     # español de Argentina (voseo)
humanizador-ia check texto.md --format json    # para scripts y CI
humanizador-ia check docs/*.md --max-score 20  # falla en CI si algún archivo pasa de 20
humanizador-ia compare antes.md despues.md     # puntaje antes y después
humanizador-ia catalog --lang es-CO            # ver el catálogo
humanizador-ia langs                           # variantes disponibles
```

La salida sale en español o en portugués según el idioma del texto. Ejemplo con [examples/antes.md](examples/antes.md):

```text
examples/antes.md:3:1: [media] es-apertura-mundo-actual: «En el mundo actual»
examples/antes.md:3:87: [media] es-conector-cabe-destacar: «Cabe destacar que»
examples/antes.md:5:1: [fuerte] es-apertura-vamos-a-sumergirnos: «Sumerjámonos»
...
examples/antes.md: 97 palabras, 17 hallazgos, puntaje 175.0 por 1000 palabras (suena a IA) [es]

$ humanizador-ia compare examples/antes.md examples/despues.md
antes:     175.0 por 1000 palabras, 17 hallazgos (suena a IA)
después:     0.0 por 1000 palabras, 0 hallazgos (suena humano)
cambio:   -175.0
```

### Skill para Claude Code

En Claude Code:

```text
/plugin marketplace add hvilleg-dev/Humanizador-IA
/plugin install humanizador-ia@humanizador-ia
```

Luego pide, por ejemplo, "humaniza este texto para Colombia". La skill mide con el linter, reescribe siguiendo el catálogo sin cambiar los hechos y te muestra el puntaje antes y después. Para instalarla a mano, copia `claude-plugin/skills/humanizador-ia` en `~/.claude/skills/`.

### Qué hace y qué no hace

| Hace | No hace |
| --- | --- |
| Marca muletillas, anglicismos, formato de chatbot, tuteo en textos para Argentina y palabras de España que suenan ajenas en Latinoamérica | No reescribe solo: el linter señala y sugiere; la reescritura la haces tú o la skill |
| Da un puntaje por cada 1000 palabras para comparar antes y después | No dice si un texto lo escribió una IA: mide estilo, no autoría |
| Corre 100 % local, sin red y sin telemetría | No sirve para engañar detectores ni para presentar como propio un trabajo que lo prohíbe |
| Ignora bloques de código, código en línea y URLs | No revisa gramática ni ortografía en general (para eso, un corrector) |
| Explica cada patrón con un ejemplo y una alternativa | No es infalible: hay falsos positivos, y para eso está la plantilla de issue |

### Cómo se calcula el puntaje

Cada hallazgo pesa según su severidad (1 leve, 2 media, 3 fuerte). El puntaje es la suma de pesos por cada 1000 palabras; los textos de menos de 200 palabras se cuentan como 200 para que un solo hallazgo no dispare el número. Bandas: menos de 8 "suena humano", menos de 20 "algunos tics", menos de 40 "se nota la IA", y desde 40 "suena a IA".

### Variantes

| Código | Patrones | Qué agrega |
| --- | --- | --- |
| `es` | 88 | Base común del español |
| `es-PE` | 100 | Formas de España que en Perú suenan ajenas (móvil, ordenador, vosotros…) |
| `es-MX` | 101 | Formas de España que en México suenan ajenas (zumo, aparcar, alquilar…) |
| `es-CO` | 101 | Formas de España que en Colombia suenan ajenas (aparcar, camarero, billete de avión…) |
| `es-AR` | 103 | Tuteo en lugar de voseo (tienes, puedes, tú) y palabras de España (autobús, nevera, fresa…) |
| `pt-BR` | 95 | Portugués de Brasil, incluido el gerundismo y formas de Portugal |

¿Tu país no está? Abre un issue "Agrega un patrón de tu país" o "Nueva variante", o manda un PR: cada patrón es un bloque de 8 líneas en `src/humanizador_ia/catalogs/`. Ver [CONTRIBUTING.md](CONTRIBUTING.md).

### Privacidad

Nada sale de tu máquina. El paquete no tiene dependencias de ejecución, no hace llamadas de red y no tiene telemetría.

## Proyecto

- [Resumen ejecutivo](docs/resumen-ejecutivo.md) · [Roadmap](docs/roadmap.md) · [Contexto del portafolio](docs/contexto-portafolio.md)
- [CHANGELOG](CHANGELOG.md) · [Cómo contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md)
- Inspirado en la idea de los humanizadores para otros idiomas; el código y el catálogo de este repo son propios y no copian texto ni código de esos proyectos.

Licencia: [MIT](LICENSE).
