# Cómo contribuir

**Español** · [Português](CONTRIBUTING.pt.md)

¡Gracias! La forma más útil de ayudar es aportar patrones de tu país o avisar de falsos positivos.

## Agregar un patrón

1. Elige el archivo: `src/humanizador_ia/catalogs/es.toml` (todo el español), `es-PE.toml`, `es-MX.toml`, `es-CO.toml`, `es-AR.toml` o `pt-BR.toml`. Para un país nuevo, crea `es-XX.toml` con `extends = ["es"]`.
2. Agrega un bloque:

   ```toml
   [[patterns]]
   id = "es-conector-cabe-destacar"     # único, con prefijo del idioma
   category = "conector"
   severity = 2                          # 1 leve, 2 media, 3 fuerte
   pattern = '''\bcabe destacar que\b''' # regex de Python, sin distinguir mayúsculas
   why = "Relleno: si cabe destacarlo, solo dilo."
   example = "Cabe destacar que el plazo vence el viernes."  # debe coincidir
   better = "El plazo vence el viernes."                     # no debe coincidir
   ```

3. Regenera la referencia de la skill y corre los tests:

   ```bash
   uv sync
   uv run python scripts/gen_skill_refs.py
   uv run pytest && uv run ruff check . && uv run ruff format --check .
   ```

Los ejemplos y alternativas deben ser tuyos (no copies texto de otros proyectos ni de libros) y los patrones deben ser tics reales, no simples preferencias.

## Reportar un falso positivo

Usa la plantilla "Falso positivo" con la frase, la variante y por qué es natural.

## Etiquetas

- `falso positivo`, `patrón nuevo`, `nueva variante`, `error` y `mejora` dicen de qué trata el issue.
- `es`, `es-PE`, `es-MX`, `es-CO`, `es-AR` y `pt-BR` dicen a qué catálogo afecta.
- `catálogo`, `cli` y `skill` dicen qué parte del código toca.
- `good first issue` marca lo que se puede resolver sin conocer el proyecto.

## GIF de demo

Si cambias la salida del CLI o los ejemplos, regenera `docs/demo.gif` y `docs/demo.pt.gif` con `uv run --with pillow python scripts/make_demo_gif.py`, y el diagrama y las capturas del README con `uv run --with pillow python scripts/make_readme_images.py`.

## Código

- Python 3.11+, sin dependencias de ejecución. Nada de red ni telemetría.
- Sin dependencias GPL o AGPL.
- Commits pequeños; actualiza el CHANGELOG en la sección "Sin publicar".
