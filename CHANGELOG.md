# Registro de cambios

Todos los cambios notables. Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones con [SemVer](https://semver.org/lang/es/).

## [Sin publicar]

### Agregado

- Diagrama de cómo funciona y capturas reales de la salida (hallazgos explicados y texto antes y después) en el README en español y en portugués, generados con `scripts/make_readme_images.py`.
- Sección «Empieza en un minuto» / «Comece em um minuto» con la instalación paso a paso en Windows, macOS y Linux.

## [0.2.0] - 2026-12-26

### Cambiado (incompatible)

- El repositorio se llama ahora **Humanizador-IA**: enlaces, instalación y metadatos apuntan al nombre nuevo. El plugin, la skill y el marketplace pasan a llamarse `humanizador-ia` (se instala con `/plugin install humanizador-ia@humanizador-ia`). El comando de terminal y el paquete también pasan a llamarse `humanizador-ia` (antes `suena-humano`); el módulo de Python es `humanizador_ia`.
- Un README por idioma: `README.md` en español y `README.pt.md` en portugués, cada uno con un enlace al otro. Lo mismo con `CONTRIBUTING.md` y `CONTRIBUTING.pt.md`.
- La categoría de calcos pasa a llamarse «anglicismo», y las explicaciones del catálogo ya no citan frases de otro idioma.
- El proyecto es solo de español y portugués: README, CONTRIBUTING, SECURITY y plantillas de issue y PR en esos dos idiomas.
- La salida del linter sale en español o en portugués según el idioma del texto. El campo `band` del JSON sigue el idioma del texto.
- `check --format json` devuelve siempre una lista, aunque se analice un solo archivo; `compare --format json` incluye los nombres de los archivos.
- La ayuda del comando (`--help`) y los mensajes de error están en español y portugués; los errores de lectura salen con código 2 y sin traza.

### Agregado

- Variantes `es-CO` (Colombia, 101 patrones) y `es-AR` (Argentina, 103 patrones, marca el tuteo donde se espera voseo).
- GIF de demo en español (`docs/demo.gif`) y en portugués (`docs/demo.pt.gif`), con el nombre Humanizador IA, generados con `scripts/make_demo_gif.py` a partir de la salida real del linter; ejemplos en portugués en `examples/antes.pt.md` y `examples/depois.pt.md`.
- Plantillas de issue "Nueva variante" y "Error del programa", y etiquetas en español: `falso positivo`, `patrón nuevo`, `nueva variante`, una por catálogo y una por área.
- Código de conducta en español y portugués, política de seguridad con versiones con soporte y preguntas frecuentes en los README.
- CI en Linux, Windows y macOS con Python 3.11 a 3.14, comprobación de tipos con mypy, prueba del paquete construido y escaneo de secretos verificado con checksum.

### Corregido

- Seis patrones podían tardar minutos con archivos llenos de líneas en blanco; ahora son lineales.
- Los archivos grandes se procesan mucho más rápido (cálculo de líneas y columnas).
- Archivos con BOM, saltos de línea de Windows y entrada por tubería en Windows.
- Detección de idioma más precisa y sin contar bloques de código; bloques de código sin cerrar o con sangría se ignoran.
- El resumen usa singular cuando hay un solo hallazgo.

## [0.1.0] - 2026-12-22

### Agregado

- Catálogos `es` (88 patrones), `es-PE` (100), `es-MX` (101) y `pt-BR` (95), cada patrón con explicación, ejemplo y alternativa.
- CLI `suena-humano` con `check`, `compare`, `catalog` y `langs`, salida de texto o JSON y `--max-score` para CI.
- Puntaje por cada 1000 palabras con piso de 200 palabras para textos cortos y bandas de lectura.
- Detección automática de español o portugués; se ignoran bloques de código, código en línea y URLs.
- Skill y plugin de Claude Code con el catálogo de referencia.
- CI con tests, ruff y escaneo de secretos; plantillas de issue; README bilingüe.

[Sin publicar]: https://github.com/hvilleg-dev/Humanizador-IA/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/hvilleg-dev/Humanizador-IA/releases/tag/v0.2.0
[0.1.0]: https://github.com/hvilleg-dev/Humanizador-IA/commit/69103b2
