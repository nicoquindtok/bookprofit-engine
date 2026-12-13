# Traducción y localización bilingüe

## Regla de producción

Cada proyecto produce dos ediciones textuales independientes:

- `en-US`: inglés estadounidense y manuscrito maestro inicial;
- `es`: español neutro internacional derivado del maestro aprobado.

No redactar dos libros desde cero. No comenzar la versión española hasta que una versión exacta del maestro en-US haya superado revisión editorial y aprobación humana.

## Fuente de verdad

`BOOK_BRIEF.md` conserva concepto, público de necesidad, propuesta, estructura, metodología, ejercicios, investigación factual y autoría compartidos. Cada idioma mantiene manuscrito, metadatos, marketing textual y evaluación propios.

Una variante no sobrescribe a la otra. Las reglas compartidas se referencian; no se duplican con valores divergentes.

## Registro de traducción

`manuscript/es/TRANSLATION_NOTES.md` registra:

- ID, versión y hash de la fuente en-US;
- fecha de inicio y cierre;
- responsable y herramientas;
- clasificación de IA;
- versión española;
- norma lingüística;
- glosario y hoja de estilo;
- elementos localizables;
- decisiones culturales, de unidades y terminología;
- incidencias y cambios;
- controles de integridad, fidelidad y naturalidad;
- revisiones realizadas y limitaciones.

## Flujo obligatorio

1. Aprobar y congelar una versión del maestro en-US.
2. Crear brief lingüístico, glosario y mapa de elementos localizables.
3. Traducir el contenido completo conservando estructura, ejercicios, referencias, llamadas y promesas.
4. Localizar expresiones, ejemplos, referencias culturales, unidades, puntuación y terminología.
5. Comparar integridad y fidelidad bilingües.
6. Realizar edición monolingüe en español neutro internacional.
7. Ejecutar controles deterministas configurados para español y revisión semántica.
8. Corregir problemas localizados, recalcular versión/hash y repetir controles afectados.
9. Investigar y preparar título, subtítulo, keywords, categorías, precio, descripción y marketing por mercado; no traducir metadata automáticamente.

## Localización

La versión española debe sonar natural para distintos países hispanohablantes. Evitar regionalismos innecesarios, calcos sintácticos y traducción palabra por palabra.

Cuando una diferencia regional sea material:

- elegir un término ampliamente comprensible;
- explicar una variante solo si aporta valor;
- registrar la decisión;
- adaptar unidades y conservar equivalencia útil;
- reemplazar ejemplos culturales que no funcionen sin cambiar evidencia ni mecanismo;
- no crear por omisión una edición exclusivamente española o exclusivamente latinoamericana.

La localización puede cambiar forma, longitud, modismo y ejemplo. No puede inventar afirmaciones, modificar el método ni ampliar la promesa sin reabrir el control editorial.

## Control de paridad

Comprobar por separado:

- partes, capítulos, subsecciones, ejercicios, tablas, notas, llamadas, referencias y enlaces;
- orden y completitud;
- ausencia de omisiones y adiciones injustificadas;
- significado, intención, tono y nivel de exigencia;
- coherencia del glosario;
- ejemplos, unidades y referencias culturales;
- promesas, advertencias y límites;
- naturalidad, gramática, ortografía y puntuación;
- metadata y marketing de esa edición respecto de su interior.

Un cotejo de conteos o encabezados no sustituye la comparación semántica. La pregunta final es si una persona del mercado objetivo entiende y puede aplicar la misma instrucción.

## Control de cambios

Clasificar cambios posteriores del maestro como:

- **sin impacto:** puntuación o formato sin efecto semántico;
- **impacto localizado:** afecta segmentos identificados;
- **impacto estructural:** modifica capítulo, ejercicio, afirmación, metodología o metadatos.

Registrar fuente cambiada → segmentos españoles afectados → versión actualizada → pruebas repetidas. Nunca asumir sincronización.

## Autora, colaboradores e IA

- Nicole Queen es la autora canónica.
- No inventar experiencias autobiográficas, credenciales ni datos personales.
- Si una herramienta de IA crea el texto o la traducción efectiva, clasificarlo como contenido generado por IA aunque reciba edición humana sustancial.
- Si una persona crea la traducción y la IA solo edita, corrige o mejora, registrar el proceso como asistido por IA conforme a las reglas vigentes.
- Antes de publicar, volver a verificar el formulario y las pautas de KDP.
- Identificar autor original y traductor en los campos de colaboradores que correspondan.

Fuentes oficiales a revalidar:

- https://kdp.amazon.com/en_US/help/topic/G200672390
- https://kdp.amazon.com/es_ES/help/topic/G200672390

## Condiciones de aceptación editorial

- fuente exacta identificada;
- contenido completo y en orden;
- significado y tono conservados;
- español natural, no literal;
- glosario coherente;
- adaptaciones justificadas;
- cero adiciones sustantivas no registradas;
- promesa y método intactos;
- clasificación de IA documentada;
- controles de calidad del idioma superados;
- aprobación humana cuando el contrato del proyecto la reserve.
