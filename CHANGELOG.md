# Changelog

Todos los cambios notables. Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones con [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

## [0.1.0] - 2026-12-22

### Agregado

- Catálogos `es` (88 patrones), `es-PE` (100), `es-MX` (101) y `pt-BR` (95), cada patrón con explicación, ejemplo y alternativa.
- CLI `suena-humano` con `check`, `compare`, `catalog` y `langs`, salida de texto o JSON y `--max-score` para CI.
- Puntaje por cada 1000 palabras con piso de 200 palabras para textos cortos y bandas de lectura.
- Detección automática de español o portugués; se ignoran bloques de código, código en línea y URLs.
- Skill y plugin de Claude Code con el catálogo de referencia.
- CI con tests, ruff y escaneo de secretos; plantillas de issue; README bilingüe.
