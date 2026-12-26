# Como contribuir

[Español](CONTRIBUTING.md) · **Português**

Obrigado! O jeito mais útil de ajudar é contribuir com padrões do seu país ou avisar sobre falsos positivos.

- **Novo padrão:** adicione um bloco `[[patterns]]` em `src/humanizador_ia/catalogs/pt-BR.toml` (ou crie `pt-PT.toml`). Cada padrão precisa de um `example` que case com a regex e um `better` que não case. Os exemplos devem ser seus, sem copiar textos de outros projetos.
- **Depois:** rode `uv run python scripts/gen_skill_refs.py`, `uv run pytest` e `uv run ruff check .`.
- **Falso positivo:** use o modelo de issue "Falso positivo" com a frase, a variante e por que ela é natural.
- **Etiquetas:** `falso positivo`, `patrón nuevo` e `new-variant` dizem do que trata a issue; `pt-BR` e as de espanhol dizem qual catálogo; `catalog`, `cli` e `claude-skill` dizem qual parte do código.
