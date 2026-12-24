# Changelog

Todos los cambios notables. Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones con [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

### Cambiado

- README con el inglés primero y el español como complemento; la sección en inglés ahora tiene toda la documentación.
- Plantillas de issue en inglés y español, con sus etiquetas.

### Agregado

- GIF de demo (`docs/demo.gif`) generado con `scripts/make_demo_gif.py` a partir de la salida real del CLI.
- Plantilla de issue "Nueva variante" y etiquetas: `falso positivo`, `patrón nuevo`, `new-variant`, una por catálogo y una por área.

## [0.1.0] - 2026-12-22

### Agregado

- Catálogos `es` (88 patrones), `es-PE` (100), `es-MX` (101) y `pt-BR` (95), cada patrón con explicación, ejemplo y alternativa.
- CLI `suena-humano` con `check`, `compare`, `catalog` y `langs`, salida de texto o JSON y `--max-score` para CI.
- Puntaje por cada 1000 palabras con piso de 200 palabras para textos cortos y bandas de lectura.
- Detección automática de español o portugués; se ignoran bloques de código, código en línea y URLs.
- Skill y plugin de Claude Code con el catálogo de referencia.
- CI con tests, ruff y escaneo de secretos; plantillas de issue; README bilingüe.
