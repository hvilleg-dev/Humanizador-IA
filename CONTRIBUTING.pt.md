# Como contribuir

[Español](CONTRIBUTING.md) · **Português**

Obrigado! O jeito mais útil de ajudar é contribuir com padrões do seu país ou avisar sobre falsos positivos.

## Adicionar um padrão

1. Escolha o arquivo: `src/humanizador_ia/catalogs/pt-BR.toml` para o português do Brasil, `es.toml` para todo o espanhol ou o arquivo da variante (`es-PE.toml`, `es-MX.toml`, `es-CO.toml`, `es-AR.toml`). Para uma variante nova, crie `pt-PT.toml` ou `es-XX.toml` com `extends` apontando para a base.
2. Adicione um bloco:

   ```toml
   [[patterns]]
   id = "pt-conectivo-vale-destacar"        # único, com o prefixo do idioma
   category = "conectivo"
   severity = 2                              # 1 leve, 2 média, 3 forte
   pattern = '''\bvale (a pena )?destacar que\b'''  # regex do Python, sem diferenciar maiúsculas
   why = "Enchimento: se vale destacar, só diga."
   example = "Vale destacar que o prazo termina sexta."  # precisa casar com a regex
   better = "O prazo termina sexta."                     # não pode casar
   ```

3. Gere de novo a referência da skill e rode os testes:

   ```bash
   uv sync
   uv run python scripts/gen_skill_refs.py
   uv run pytest && uv run ruff check . && uv run ruff format --check . && uv run mypy
   ```

Os exemplos e as alternativas devem ser seus (não copie textos de outros projetos nem de livros), e os padrões devem ser tiques reais, não simples preferências.

## Reportar um falso positivo

Use o modelo de issue "Falso positivo" com a frase, a variante e por que ela é natural.

## Etiquetas

- `falso positivo`, `patrón nuevo`, `nueva variante`, `error` e `mejora` dizem do que trata a issue.
- `es`, `es-PE`, `es-MX`, `es-CO`, `es-AR` e `pt-BR` dizem qual catálogo é afetado.
- `catálogo`, `cli` e `skill` dizem qual parte do código é tocada.
- `good first issue` marca o que dá para resolver sem conhecer o projeto.

## GIF de demonstração

Se você mudar a saída do linter ou os exemplos, gere de novo `docs/demo.gif` e `docs/demo.pt.gif` com `uv run --with pillow python scripts/make_demo_gif.py`, e o diagrama e as capturas do README com `uv run --with pillow python scripts/make_readme_images.py`.

## Código

- Python 3.11 ou superior, sem dependências em tempo de execução. Nada de rede nem telemetria.
- Sem dependências GPL ou AGPL.
- Commits pequenos; atualize o registro de mudanças (CHANGELOG) na seção "Sin publicar".
