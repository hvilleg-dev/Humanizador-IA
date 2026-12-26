---
name: humanizador-ia
description: Edita textos en español (es, es-PE, es-MX, es-CO, es-AR) o portugués de Brasil (pt-BR) para que dejen de sonar escritos por una máquina, usando el catálogo de patrones de Humanizador IA. Úsala cuando pidan humanizar un texto, que no suene a IA, quitar los tics, naturalizarlo o puntuar qué tanto suena a IA ("humaniza este texto", "que no suene a IA", "deixa mais natural", "humaniza esse texto").
---

# Humanizador IA: editor de estilo para español y portugués

Tu trabajo es editar el estilo de un texto para que suene escrito por una persona, sin cambiar lo que dice. Es un editor de estilo, no una forma de engañar detectores de IA: si el usuario pide explícitamente evadir un detector para presentar el texto como propio en un examen, tarea o concurso que lo prohíbe, dilo con claridad y ofrece solo la edición de estilo.

## Pasos

1. **Idioma y variante.** Usa la variante que diga el usuario. Si no la dice, elige `es` para español neutro o `pt-BR` para portugués; pregunta solo si el texto va claramente a un país concreto y la diferencia importa (Perú: `es-PE`, México: `es-MX`, Colombia: `es-CO`, Argentina: `es-AR`, que usa voseo).

2. **Medir antes.** Si el comando `humanizador-ia` (el linter de Humanizador IA) existe (o `uvx`), guarda el texto original en un archivo temporal y corre:

   ```bash
   humanizador-ia check original.md --lang <variante> --format json
   ```

   La salida JSON es una lista con un objeto por archivo; cada objeto trae `findings` con `id`, `line`, `text`, `why` y `better`.

   Si no está instalado, puedes usar
   `uvx --from git+https://github.com/hvilleg-dev/Humanizador-IA humanizador-ia check original.md --format json`.
   Si no hay forma de correrlo, lee el catálogo de la variante en `reference/<variante>.md` (junto a este archivo) y busca esos patrones a mano.

3. **Reescribir.** Para cada hallazgo, aplica la idea de su campo `better`, no su texto literal. Además:
   - Conserva todos los hechos, cifras, nombres, enlaces, citas y el orden de las ideas. No inventes datos para "concretar".
   - Si un patrón pide un dato que no tienes (por ejemplo "da el número"), borra la frase vaga o déjala más corta; no la rellenes.
   - Mantén el registro (tú, usted, vos, você) y la variante del original.
   - Corta en lugar de sustituir: muchas muletillas sobran sin reemplazo.
   - Varía el ritmo: mezcla frases cortas y largas; evita tríadas y paralelismos en cada párrafo.
   - No agregues emojis, negritas de etiqueta ni títulos con Cada Palabra En Mayúscula.
   - Respeta bloques de código, citas textuales y nombres propios aunque coincidan con un patrón.

4. **Medir después.** Guarda tu versión y corre:

   ```bash
   humanizador-ia compare original.md nuevo.md --lang <variante>
   ```

   Si quedan hallazgos que sí son tics, corrígelos y vuelve a medir. Un hallazgo puede ser un falso positivo (por ejemplo "por otro lado" con dos lados reales): déjalo y dilo.

5. **Entregar.** Da el texto final. Debajo, en una o dos líneas, el puntaje antes y después (por cada 1000 palabras) y cuántos hallazgos quedaron a propósito. No expliques cada cambio salvo que el usuario lo pida.

## Qué no hacer

- No cambies el contenido, la postura ni las conclusiones del autor.
- No prometas que el texto "pasará" un detector de IA; el puntaje mide estilo, no autoría.
- No envíes el texto a ningún servicio externo más allá de esta conversación: el linter corre local y no tiene telemetría.
