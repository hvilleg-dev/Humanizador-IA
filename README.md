# Humanizador de IA en español y portugués · Humanizador de IA em português (suena-humano)

**ES:** Humanizador de IA de código abierto para español y portugués: linter de estilo, catálogo de patrones de escritura de IA y skill de Claude Code para que el texto escrito con IA suene humano. Cubre Perú, México, Colombia, Argentina y Brasil.

**PT:** Humanizador de IA de código aberto para espanhol e português: linter de estilo, catálogo de padrões de escrita de IA e skill do Claude Code para que o texto escrito com IA soe humano. Cobre o português do Brasil e cinco variantes do espanhol.

[![CI](https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia/actions/workflows/ci.yml/badge.svg)](https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia/actions/workflows/ci.yml)
![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![es-PE · es-MX · es-CO · es-AR · pt-BR](https://img.shields.io/badge/variantes-es--PE%20%C2%B7%20es--MX%20%C2%B7%20es--CO%20%C2%B7%20es--AR%20%C2%B7%20pt--BR-orange)

![Demo: suena-humano puntúa un texto antes y después](docs/demo.gif)

[Español](#español) · [Português](#português)

---

## Español

`suena-humano` detecta los tics que delatan un texto generado por IA ("En el mundo actual…", "Cabe destacar que…", "Sumerjámonos…", "¿El resultado?", rayas con espacios, viñetas con emoji, calcos del inglés, palabras de España en textos latinoamericanos) y te dice cómo escribirlo mejor. Trae unos 100 patrones por variante, cada uno con ejemplo y alternativa, y un puntaje por cada 1000 palabras para medir el antes y el después.

### Instalar (una línea)

```bash
uv tool install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia
```

Con pipx: `pipx install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia`. Sin instalar nada: `uvx --from git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia suena-humano check texto.md`.

### Usar

```bash
suena-humano check texto.md                  # detecta solo si es español o portugués
suena-humano check texto.md --lang es-AR     # español de Argentina (voseo)
suena-humano check texto.md --format json    # para scripts y CI
suena-humano check docs/*.md --max-score 20  # falla en CI si algún archivo pasa de 20
suena-humano compare antes.md despues.md     # puntaje antes y después
suena-humano catalog --lang es-CO            # ver el catálogo
suena-humano langs                           # variantes disponibles
```

La salida sale en español o en portugués según el idioma del texto. Ejemplo con [examples/antes.md](examples/antes.md):

```text
examples/antes.md:3:1: [media] es-apertura-mundo-actual: «En el mundo actual»
examples/antes.md:3:87: [media] es-conector-cabe-destacar: «Cabe destacar que»
examples/antes.md:5:1: [fuerte] es-apertura-vamos-a-sumergirnos: «Sumerjámonos»
...
examples/antes.md: 97 palabras, 17 hallazgos, puntaje 175.0 por 1000 palabras (suena a IA) [es]

$ suena-humano compare examples/antes.md examples/despues.md
antes:     175.0 por 1000 palabras, 17 hallazgos (suena a IA)
después:     0.0 por 1000 palabras, 0 hallazgos (suena humano)
cambio:   -175.0
```

### Skill para Claude Code

En Claude Code:

```text
/plugin marketplace add hvilleg-dev/ai-humanizer-humanizador-ia
/plugin install suena-humano@ai-humanizer-humanizador-ia
```

Luego pide, por ejemplo, "humaniza este texto para Colombia". La skill mide con el linter, reescribe siguiendo el catálogo sin cambiar los hechos y te muestra el puntaje antes y después. Para instalarla a mano, copia `claude-plugin/skills/suena-humano` en `~/.claude/skills/`.

### Qué hace y qué no hace

| Hace | No hace |
| --- | --- |
| Marca muletillas, calcos del inglés, formato de chatbot, tuteo en textos para Argentina y palabras de España que suenan ajenas en Latinoamérica | No reescribe solo: el linter señala y sugiere; la reescritura la haces tú o la skill |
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

¿Tu país no está? Abre un issue "Agrega un patrón de tu país" o "Nueva variante", o manda un PR: cada patrón es un bloque de 8 líneas en `src/suena_humano/catalogs/`. Ver [CONTRIBUTING.md](CONTRIBUTING.md).

### Privacidad

Nada sale de tu máquina. El paquete no tiene dependencias de ejecución, no hace llamadas de red y no tiene telemetría.

---

## Português

`suena-humano` detecta os tiques que denunciam um texto gerado por IA ("No mundo atual…", "Vale destacar que…", "Vamos mergulhar…", "O resultado?", travessões dramáticos, marcadores com emoji, calques do inglês, gerundismo e formas de Portugal em textos brasileiros) e mostra como escrever melhor. São cerca de 100 padrões por variante, cada um com exemplo e alternativa, e uma pontuação por 1000 palavras para medir o antes e o depois.

### Instalar (uma linha)

```bash
uv tool install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia
```

Com pipx: `pipx install git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia`. Sem instalar: `uvx --from git+https://github.com/hvilleg-dev/ai-humanizer-humanizador-ia suena-humano check texto.md`.

### Usar

```bash
suena-humano check texto.md                  # detecta sozinho espanhol ou português
suena-humano check texto.md --lang pt-BR     # português do Brasil
suena-humano check texto.md --format json    # para scripts e CI
suena-humano check docs/*.md --max-score 20  # falha no CI se algum arquivo passar de 20
suena-humano compare antes.md depois.md      # pontuação antes e depois
suena-humano catalog --lang pt-BR            # ver o catálogo
```

Com um texto em português, a saída sai em português:

```text
-:1:1: [média] pt-calque-gerundismo: «Vou estar enviando»
-:1:40: [forte] pt-chat-espero-que-ajude: «Espero que isso ajude»
-: 10 palavras, 2 ocorrências, pontuação 25.0 por 1000 palavras (dá para notar a IA) [pt-BR]
```

### Skill do Claude Code

```text
/plugin marketplace add hvilleg-dev/ai-humanizer-humanizador-ia
/plugin install suena-humano@ai-humanizer-humanizador-ia
```

Depois peça, por exemplo, "deixa este texto mais natural". A skill mede o texto, reescreve com o catálogo sem mudar os fatos e mostra a pontuação antes e depois.

### O que faz e o que não faz

| Faz | Não faz |
| --- | --- |
| Marca muletas, calques do inglês, formato de chatbot, gerundismo e formas de Portugal | Não reescreve sozinho: o linter aponta e sugere; quem reescreve é você ou a skill |
| Dá uma pontuação por 1000 palavras para comparar antes e depois | Não diz se um texto foi escrito por IA: mede estilo, não autoria |
| Roda 100% local, sem rede e sem telemetria | Não serve para enganar detectores nem para apresentar como seu um trabalho onde isso é proibido |
| Ignora blocos de código, código em linha e URLs | Não revisa gramática nem ortografia em geral |
| Explica cada padrão com exemplo e alternativa | Não é infalível: reporte os falsos positivos |

### Pontuação

Cada ocorrência pesa 1 (leve), 2 (média) ou 3 (forte). A pontuação é a soma dos pesos por 1000 palavras, com mínimo de 200 palavras para textos curtos. Faixas: abaixo de 8 "soa humano", abaixo de 20 "alguns tiques", abaixo de 40 "dá para notar a IA", e a partir de 40 "soa como IA".

### Privacidade

Nada sai da sua máquina: sem dependências em tempo de execução, sem chamadas de rede e sem telemetria.

Quer contribuir com padrões do Brasil ou de Portugal? Veja [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Proyecto · Projeto

- [Resumen ejecutivo](docs/resumen-ejecutivo.md) · [Roadmap](docs/roadmap.md) · [Contexto del portafolio](docs/contexto-portafolio.md)
- [CHANGELOG](CHANGELOG.md) · [CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md)
- Inspirado en la idea de los humanizadores para otros idiomas; el código y el catálogo de este repo son propios y no copian texto ni código de esos proyectos. / Inspirado na ideia dos humanizadores para outros idiomas; código e catálogo próprios.

Licencia / Licença: [MIT](LICENSE).
