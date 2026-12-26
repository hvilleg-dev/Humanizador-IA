# Hoja de ruta

Versiones con [SemVer](https://semver.org/lang/es/). Lo hecho queda en el [registro de cambios](../CHANGELOG.md).

## v0.1.0 (hecho)

- Catálogo es (88), es-PE (100), es-MX (101) y pt-BR (95), con ejemplo y alternativa probados en CI.
- CLI `check`, `compare`, `catalog` y `langs`; salida de texto y JSON; `--max-score` para CI.
- Detección automática español o portugués.
- Skill y plugin de Claude Code con el catálogo de referencia incluido.

## v0.2.0 (hecho)

- GIF de demo en español y en portugués.
- Variantes es-CO (101 patrones) y es-AR (103, con voseo).
- README y plantillas en español y portugués; salida del linter en el idioma del texto.
- Nombre único: repositorio Humanizador-IA, comando, paquete y skill `humanizador-ia`.
- CI en Linux, Windows y macOS.

## v0.3 (siguiente)

- Comentario `<!-- humanizador-ia: ignore -->` para saltar un párrafo o un patrón.
- Archivo de configuración (`.humanizador-ia.toml`) para desactivar patrones por proyecto.
- Detectores de estructura que no caben en una regex: tríadas repetidas, párrafos con el mismo arranque y exceso de frases de igual largo.
- Publicación en PyPI desde CI con cada tag.
- Más variantes: es-CL, es-VE, es-EC y pt-PT.
- Acción de GitHub que comenta en el PR los tics de los archivos Markdown cambiados.
- Corpus pequeño de textos humanos para medir falsos positivos en CI.

## Más adelante

- Extensión para editores (VS Code) usando la salida JSON.
- Catálogo publicado como datos (JSON) para que otros linters lo reutilicen.

## Fuera de alcance

- Evadir detectores de IA.
- Corrección gramatical u ortográfica general.
- Cualquier envío de texto a servicios externos.
