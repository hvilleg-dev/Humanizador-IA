# Resumen ejecutivo

## El problema

El texto escrito con ayuda de IA tiene tics reconocibles: aperturas de relleno, conectores inflados, contrastes dramáticos ("no se trata de X, sino de Y"), viñetas con emoji, calcos del inglés y, en Latinoamérica, palabras de España que el modelo usa por defecto. Los lectores los notan y desconfían del mensaje.

Las herramientas abiertas más populares para "humanizar" texto trabajan en inglés o en chino. En español y portugués casi no hay alternativas abiertas, y ninguna distingue variantes como Perú, México, Colombia, Argentina o Brasil.

## La solución

Humanizador IA (comando `suena-humano`) es un editor de estilo con tres piezas:

1. **Catálogo abierto** de unos 100 patrones por variante (es-PE, es-MX, es-CO, es-AR, pt-BR), cada uno con su explicación, un ejemplo y una alternativa. Está en archivos TOML fáciles de leer y de ampliar.
2. **Linter de línea de comandos** que marca cada tic con su línea y columna y da un puntaje por cada 1000 palabras para comparar el antes y el después. Sirve en la terminal, en scripts (JSON) y en CI (`--max-score`).
3. **Skill de Claude Code** que mide el texto, lo reescribe siguiendo el catálogo sin cambiar los hechos y muestra el puntaje final.

## Para quién

- Equipos de comunicación, marketing y ministerios que publican en español o portugués y usan IA para borradores.
- Desarrolladores que quieren un control de estilo en la documentación o en los textos de su producto.
- Personas de cada país que quieran aportar los patrones de su variante.

## Principios

- Es un editor de estilo, no una herramienta para engañar detectores de IA ni para presentar como propio un trabajo donde no se permite.
- Todo corre local: sin red, sin telemetría y sin dependencias de ejecución.
- Licencia MIT; catálogo y código propios.

## Cómo medimos el éxito

- Estrellas, forks e instalaciones del plugin en las dos semanas siguientes a hacerlo público.
- Issues y PRs de patrones nuevos de otros países.
- Tasa baja de falsos positivos reportados frente a patrones aportados.
