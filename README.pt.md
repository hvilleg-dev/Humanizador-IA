# Humanizador IA

[Español](README.md) · **Português**

Humanizador IA é um humanizador de IA de código aberto para espanhol e português: linter de estilo, catálogo de padrões de escrita de IA e skill do Claude Code para que o texto escrito com IA soe humano. Cobre o português do Brasil e cinco variantes do espanhol. O comando é `humanizador-ia`.

[![CI](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml/badge.svg)](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml)
![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![es-PE · es-MX · es-CO · es-AR · pt-BR](https://img.shields.io/badge/variantes-es--PE%20%C2%B7%20es--MX%20%C2%B7%20es--CO%20%C2%B7%20es--AR%20%C2%B7%20pt--BR-orange)

![Demonstração do Humanizador IA: pontuação de um texto antes e depois](docs/demo.pt.gif)

`humanizador-ia` detecta os tiques que denunciam um texto gerado por IA ("No mundo atual…", "Vale destacar que…", "Vamos mergulhar…", "O resultado?", travessões dramáticos, marcadores com emoji, anglicismos, gerundismo e formas de Portugal em textos brasileiros) e mostra como escrever melhor. São cerca de 100 padrões por variante, cada um com exemplo e alternativa, e uma pontuação por 1000 palavras para medir o antes e o depois.

### Instalar (uma linha)

```bash
uv tool install git+https://github.com/hvilleg-dev/Humanizador-IA
```

Com pipx: `pipx install git+https://github.com/hvilleg-dev/Humanizador-IA`. Sem instalar: `uvx --from git+https://github.com/hvilleg-dev/Humanizador-IA humanizador-ia check texto.md`.

### Usar

```bash
humanizador-ia check texto.md                  # detecta sozinho espanhol ou português
humanizador-ia check texto.md --lang pt-BR     # português do Brasil
humanizador-ia check texto.md --format json    # para scripts e CI
humanizador-ia check docs/*.md --max-score 20  # falha no CI se algum arquivo passar de 20
humanizador-ia compare antes.md depois.md      # pontuação antes e depois
humanizador-ia catalog --lang pt-BR            # ver o catálogo
```

Com um texto em português, a saída sai em português:

```text
-:1:1: [média] pt-calque-gerundismo: «Vou estar enviando»
-:1:40: [forte] pt-chat-espero-que-ajude: «Espero que isso ajude»
-: 10 palavras, 2 ocorrências, pontuação 25.0 por 1000 palavras (dá para notar a IA) [pt-BR]
```

### Skill do Claude Code

```text
/plugin marketplace add hvilleg-dev/Humanizador-IA
/plugin install humanizador-ia@humanizador-ia
```

Depois peça, por exemplo, "deixa este texto mais natural". A skill mede o texto, reescreve com o catálogo sem mudar os fatos e mostra a pontuação antes e depois.

### O que faz e o que não faz

| Faz | Não faz |
| --- | --- |
| Marca muletas, anglicismos, formato de chatbot, gerundismo e formas de Portugal | Não reescreve sozinho: o linter aponta e sugere; quem reescreve é você ou a skill |
| Dá uma pontuação por 1000 palavras para comparar antes e depois | Não diz se um texto foi escrito por IA: mede estilo, não autoria |
| Roda 100% local, sem rede e sem telemetria | Não serve para enganar detectores nem para apresentar como seu um trabalho onde isso é proibido |
| Ignora blocos de código, código em linha e URLs | Não revisa gramática nem ortografia em geral |
| Explica cada padrão com exemplo e alternativa | Não é infalível: reporte os falsos positivos |

### Pontuação

Cada ocorrência pesa 1 (leve), 2 (média) ou 3 (forte). A pontuação é a soma dos pesos por 1000 palavras, com mínimo de 200 palavras para textos curtos. Faixas: abaixo de 8 "soa humano", abaixo de 20 "alguns tiques", abaixo de 40 "dá para notar a IA", e a partir de 40 "soa como IA".

### Variantes

| Código | Padrões | O que acrescenta |
| --- | --- | --- |
| `pt-BR` | 95 | Português do Brasil, com gerundismo e formas de Portugal |
| `es` | 88 | Base comum do espanhol |
| `es-PE` | 100 | Formas da Espanha que soam estranhas no Peru |
| `es-MX` | 101 | Formas da Espanha que soam estranhas no México |
| `es-CO` | 101 | Formas da Espanha que soam estranhas na Colômbia |
| `es-AR` | 103 | Tuteio em vez de voseio e palavras da Espanha |

### Privacidade

Nada sai da sua máquina: sem dependências em tempo de execução, sem chamadas de rede e sem telemetria.

Quer contribuir com padrões do Brasil ou de Portugal? Veja [Como contribuir](CONTRIBUTING.pt.md).

## Projeto

- [Resumo executivo (em espanhol)](docs/resumen-ejecutivo.md) · [Roadmap (em espanhol)](docs/roadmap.md)
- [CHANGELOG](CHANGELOG.md) · [Como contribuir](CONTRIBUTING.pt.md) · [Segurança](SECURITY.md)
- Inspirado na ideia dos humanizadores para outros idiomas; o código e o catálogo deste repo são próprios e não copiam texto nem código desses projetos.

Licença: [MIT](LICENSE).
