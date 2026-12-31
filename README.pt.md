# Humanizador IA: humanizador de IA grátis para português e espanhol

[Español](README.md) · **Português**

Humanizador IA é um humanizador de texto de IA grátis e de código aberto. Encontra os tiques que o ChatGPT, o Claude, o Gemini e outras IAs deixam em textos em português e espanhol, mostra como escrever melhor e pontua o texto antes e depois para deixar o texto mais humano e natural. Tem português do Brasil e cinco variantes do espanhol, roda 100% no seu computador e inclui uma skill do Claude Code que reescreve o texto. Comando: `humanizador-ia`.

[![CI](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml/badge.svg)](https://github.com/hvilleg-dev/Humanizador-IA/actions/workflows/ci.yml)
![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![es-PE · es-MX · es-CO · es-AR · pt-BR](https://img.shields.io/badge/variantes-es--PE%20%C2%B7%20es--MX%20%C2%B7%20es--CO%20%C2%B7%20es--AR%20%C2%B7%20pt--BR-orange)

![Demonstração do Humanizador IA: pontuação de um texto antes e depois](docs/demo.pt.gif)

Marca aberturas de enchimento ("No mundo atual…"), conectivos inflados ("Vale destacar que…"), metáforas gastas ("Vamos mergulhar…"), perguntas retóricas ("O resultado?"), travessões dramáticos, marcadores com emoji, anglicismos, gerundismo e formas de Portugal em textos brasileiros. São de 88 a 103 padrões por variante, cada um com exemplo e alternativa.

![Como o Humanizador IA funciona: seu texto, detecção do idioma, busca dos tiques, ocorrências com pontuação e reescrita](docs/diagrama.pt.svg)

## Comece em um minuto

1. Instale o [uv](https://docs.astral.sh/uv/getting-started/installation/), o instalador de Python que o projeto usa. Só precisa fazer uma vez.
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - macOS e Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
2. Instale o Humanizador IA:

   ```bash
   uv tool install git+https://github.com/hvilleg-dev/Humanizador-IA
   ```

3. Salve seu texto em um arquivo, por exemplo `texto.md`, e revise:

   ```bash
   humanizador-ia check texto.md
   ```

4. Corrija o que ele marca, à mão ou com a [skill do Claude Code](#humanizar-textos-com-o-claude-code-skill), e meça a mudança:

   ```bash
   humanizador-ia compare texto.md texto-novo.md
   ```

Com pipx: `pipx install git+https://github.com/hvilleg-dev/Humanizador-IA`. Sem instalar: `uvx --from git+https://github.com/hvilleg-dev/Humanizador-IA humanizador-ia check texto.md`.

## Como humanizar um texto no terminal

```bash
humanizador-ia check texto.md                  # detecta sozinho se é espanhol ou português
humanizador-ia check texto.md --lang pt-BR     # português do Brasil
humanizador-ia check texto.md --format json    # para scripts e CI (sempre uma lista)
humanizador-ia check docs/*.md --max-score 20  # falha no CI se algum arquivo passar de 20
humanizador-ia compare antes.md depois.md      # pontuação antes e depois
humanizador-ia catalog --lang pt-BR            # ver o catálogo
humanizador-ia langs                           # variantes disponíveis
```

Com um texto em português, a saída sai em português. Exemplo com [examples/antes.pt.md](examples/antes.pt.md):

```text
$ humanizador-ia check examples/antes.pt.md -q
examples/antes.pt.md:1:1: [forte] pt-chat-claro: «Claro!»
examples/antes.pt.md:3:1: [média] pt-abertura-mundo-atual: «No mundo atual»
examples/antes.pt.md:3:31: [média] pt-vocab-papel-crucial: «desempenha um papel crucial»
...
examples/antes.pt.md: 98 palavras, 17 ocorrências, pontuação 175.0 por 1000 palavras (soa como IA) [pt-BR]

$ humanizador-ia compare examples/antes.pt.md examples/depois.pt.md
antes:    175.0 por 1000 palavras, 17 ocorrências (soa como IA)
depois:     0.0 por 1000 palavras, 0 ocorrências (soa humano)
mudança: -175.0
```

## Como fica

Cada ocorrência mostra qual é a frase, por que soa como IA e como dizer melhor:

![Saída do humanizador-ia check: cada tique com a linha, a severidade, a explicação e a alternativa](docs/captura-hallazgos.pt.png)

O mesmo texto antes e depois da reescrita, com o que o linter marca destacado:

![Texto de exemplo antes (pontuação 175, soa como IA) e depois (pontuação 0, soa humano)](docs/captura-antes-despues.pt.png)

## Humanizar textos com o Claude Code (skill)

No Claude Code:

```text
/plugin marketplace add hvilleg-dev/Humanizador-IA
/plugin install humanizador-ia@humanizador-ia
```

Depois peça, por exemplo, "deixa este texto mais natural". A skill mede o texto, reescreve com o catálogo sem mudar os fatos e mostra a pontuação antes e depois. Para instalar à mão, copie `claude-plugin/skills/humanizador-ia` para `~/.claude/skills/`.

## O que faz e o que não faz

| Faz | Não faz |
| --- | --- |
| Marca vícios de linguagem, anglicismos, formato de chatbot, gerundismo e formas de Portugal | Não reescreve sozinho: o linter aponta e sugere; quem reescreve é você ou a skill |
| Dá uma pontuação por 1000 palavras para comparar antes e depois | Não diz se um texto foi escrito por IA: mede estilo, não autoria |
| O linter roda 100% local, sem rede e sem telemetria | Não serve para enganar detectores nem para apresentar como seu um trabalho onde isso é proibido |
| Ignora blocos de código, código em linha e URLs | Não revisa gramática nem ortografia em geral (para isso, use um corretor) |
| Explica cada padrão com exemplo e alternativa | Não é infalível: há falsos positivos, e para isso existe o modelo de issue |

## Como a pontuação é calculada

Cada ocorrência pesa conforme a gravidade: 1 (leve), 2 (média) ou 3 (forte). A pontuação é a soma dos pesos por 1000 palavras; textos com menos de 200 palavras contam como 200, para que uma única ocorrência não dispare o número. Faixas: abaixo de 8 "soa humano", abaixo de 20 "alguns tiques", abaixo de 40 "dá para notar a IA", e a partir de 40 "soa como IA".

## Variantes

| Código | Padrões | O que acrescenta |
| --- | --- | --- |
| `pt-BR` | 95 | Português do Brasil, com gerundismo e formas de Portugal |
| `es` | 88 | Base comum do espanhol |
| `es-PE` | 100 | Formas da Espanha que soam estranhas no Peru (móvil, ordenador, vosotros…) |
| `es-MX` | 101 | Formas da Espanha que soam estranhas no México (zumo, aparcar, alquilar…) |
| `es-CO` | 101 | Formas da Espanha que soam estranhas na Colômbia (aparcar, camarero, billete de avión…) |
| `es-AR` | 103 | Tuteio em vez de voseio (tienes, puedes, tú) e palavras da Espanha (autobús, nevera, fresa…) |

Seu país não está na lista? Abra a issue "Adicione um padrão" ou "Nova variante", ou mande um PR: cada padrão é um bloco de 8 linhas em `src/humanizador_ia/catalogs/`. Veja [Como contribuir](CONTRIBUTING.pt.md).

## Perguntas frequentes

**É grátis?** Sim. É código aberto com licença MIT.

**Serve para enganar detectores de IA?** Não. Mede estilo, não autoria, e não foi feito para isso. Use para que seus textos fiquem melhores, não para esconder como foram escritos onde isso é proibido.

**Envia meu texto para a internet?** O linter não: roda no seu computador e não faz chamadas de rede. Se você usar a skill, o texto é processado pelo Claude, como em qualquer conversa no Claude Code.

**Funciona com textos do ChatGPT, do Gemini ou do Claude?** Sim. Os padrões vêm de tiques comuns a todos esses modelos.

**Posso usar no CI?** Sim: `humanizador-ia check docs/*.md --max-score 20` sai com código 1 se algum arquivo passar do limite.

## Privacidade

O linter não tem dependências em tempo de execução, não faz chamadas de rede e não tem telemetria.

## Projeto

- [Resumo executivo (em espanhol)](docs/resumen-ejecutivo.md) · [Plano de evolução (em espanhol)](docs/roadmap.md) · [Registro de mudanças (em espanhol)](CHANGELOG.md)
- [Como contribuir](CONTRIBUTING.pt.md) · [Código de conduta](CODE_OF_CONDUCT.pt.md) · [Segurança](SECURITY.md)
- Inspirado na ideia do [blader/humanizer](https://github.com/blader/humanizer); o código e o catálogo deste repo são próprios e não copiam texto nem código desse projeto.
- Projeto independente, sem afiliação com a Anthropic. Claude e Claude Code são marcas da Anthropic.

Licença: [MIT](LICENSE).
