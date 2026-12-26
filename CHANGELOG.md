# Changelog

Todos los cambios notables. Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones con [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

### Cambiado

- El repositorio se llama ahora **Humanizador-IA**: enlaces, instalación y metadatos apuntan al nombre nuevo. El plugin, la skill y el marketplace pasan a llamarse `humanizador-ia` (se instala con `/plugin install humanizador-ia@humanizador-ia`). El comando de terminal y el paquete también pasan a llamarse `humanizador-ia` (antes `suena-humano`); el módulo de Python es `humanizador_ia`.
- Un README por idioma: `README.md` en español y `README.pt.md` en portugués, cada uno con un enlace al otro. Lo mismo con `CONTRIBUTING.md` y `CONTRIBUTING.pt.md`.
- La categoría de calcos pasa a llamarse «anglicismo», y las explicaciones del catálogo ya no citan frases de otro idioma.
- El proyecto es solo de español y portugués: README, CONTRIBUTING, SECURITY y plantillas de issue y PR en esos dos idiomas.
- La salida del linter sale en español o en portugués según el idioma del texto. El campo `band` del JSON sigue el idioma del texto.

### Agregado

- Variantes `es-CO` (Colombia, 101 patrones) y `es-AR` (Argentina, 103 patrones, marca el tuteo donde se espera voseo).
- GIF de demo en español (`docs/demo.gif`) y en portugués (`docs/demo.pt.gif`), con el nombre Humanizador IA, generados con `scripts/make_demo_gif.py` a partir de la salida real del linter; ejemplos en portugués en `examples/antes.pt.md` y `examples/depois.pt.md`.
- Plantilla de issue "Nueva variante" y etiquetas: `falso positivo`, `patrón nuevo`, `new-variant`, una por catálogo (ahora también `es-CO` y `es-AR`) y una por área.

## [0.1.0] - 2026-12-22

### Agregado

- Catálogos `es` (88 patrones), `es-PE` (100), `es-MX` (101) y `pt-BR` (95), cada patrón con explicación, ejemplo y alternativa.
- CLI `suena-humano` con `check`, `compare`, `catalog` y `langs`, salida de texto o JSON y `--max-score` para CI.
- Puntaje por cada 1000 palabras con piso de 200 palabras para textos cortos y bandas de lectura.
- Detección automática de español o portugués; se ignoran bloques de código, código en línea y URLs.
- Skill y plugin de Claude Code con el catálogo de referencia.
- CI con tests, ruff y escaneo de secretos; plantillas de issue; README bilingüe.
