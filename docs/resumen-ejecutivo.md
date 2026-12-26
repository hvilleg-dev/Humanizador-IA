# Resumen ejecutivo

## El problema

El texto escrito con ayuda de IA tiene tics reconocibles: aperturas de relleno, conectores inflados, contrastes dramáticos ("no se trata de X, sino de Y"), viñetas con emoji, anglicismos y, en Latinoamérica, palabras de España que el modelo usa por defecto. Los lectores los notan y desconfían del mensaje.

Las herramientas abiertas más conocidas para "humanizar" texto trabajan en otros idiomas. En español y portugués encontramos pocas alternativas abiertas, y ninguna que distinga variantes como Perú, México, Colombia, Argentina o Brasil.

## La solución

Humanizador IA (comando `humanizador-ia`) es un editor de estilo con tres piezas:

1. **Catálogo abierto** de entre 88 y 103 patrones por variante (es-PE, es-MX, es-CO, es-AR, pt-BR), cada uno con su explicación, un ejemplo y una alternativa. Está en archivos TOML fáciles de leer y de ampliar.
2. **Linter de línea de comandos** que marca cada tic con su línea y columna y da un puntaje por cada 1000 palabras para comparar el antes y el después. Sirve en la terminal, en scripts (JSON) y en CI (`--max-score`).
3. **Skill de Claude Code** que mide el texto, lo reescribe siguiendo el catálogo sin cambiar los hechos y muestra el puntaje final.

## Para quién

- Equipos de comunicación y marketing, iglesias, ONG y personas que publican en español o portugués y usan IA para sus borradores.
- Desarrolladores que quieren un control de estilo en la documentación o en los textos de su producto.
- Personas de cada país que quieran aportar los patrones de su variante.

## Principios

- Es un editor de estilo, no una herramienta para engañar detectores de IA ni para presentar como propio un trabajo donde no se permite.
- El linter corre local: sin red, sin telemetría y sin dependencias de ejecución.
- Licencia MIT; catálogo y código propios.
