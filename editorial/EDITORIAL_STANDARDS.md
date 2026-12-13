# Estándares editoriales

## Contenido y voz

- Ediciones obligatorias: inglés estadounidense (`en-US`) y español neutro internacional (`es`). Para el primer proyecto, en-US es el maestro inicial y es se deriva después de aprobarlo.
- Tono: práctico, calmado, compasivo, directo y no paternalista.
- Lectura fragmentada: capítulos manejables, subtítulos descriptivos, listas útiles, ejercicios y resúmenes.
- Una instrucción debe poder aplicarse con distintos niveles de energía; evitar culpa, perfeccionismo y exigencias irreales.
- Separar experiencia práctica, opinión editorial y afirmación factual.
- Las afirmaciones de salud requieren evidencia adecuada o se reformulan/eliminan.
- No diagnosticar, prescribir ni prometer resultados médicos o psicológicos.
- Aplicar `TRANSLATION_AND_LOCALIZATION.md`; una traducción debe conservar significado y sonar natural, no reproducir literalmente la sintaxis del maestro.

## Estructura

- Jerarquía semántica estable: título del libro, partes, capítulos y subsecciones.
- Cada capítulo declara objetivo, desarrolla pocas ideas centrales y termina con una acción o síntesis pertinente.
- Ejercicios, listas de comprobación, ejemplos y advertencias usan etiquetas consistentes.
- El índice del archivo maestro y el índice navegable deben coincidir.

## Conexión, diferenciación y retención

- Aplicar `READER_CONNECTION_METHOD.md` de forma adaptativa, no como plantilla visible ni promesa de persuasión.
- Definir antes de redactar: perfil del lector con evidencia e hipótesis separadas, enfoque narrativo, solución diferenciada y promesas trazables.
- La apertura debe ofrecer reconocimiento preciso, perspectiva diferenciada y valor útil temprano sin paternalismo, diagnóstico ni acumulación de dolor.
- Las preguntas, escenas, brechas de información, microhooks y anticipaciones necesitan una función y una resolución; se prohíben cuotas mecánicas, cliffhangers artificiales y teasers vacíos.
- Presentar primero una versión mínima cuando una forma completa pueda elevar innecesariamente la carga cognitiva.
- Mantener un registro por libro que vincule cada promesa con evidencia de resolución; cumplir la promesa prima sobre aumentar palabras o tiempo de lectura.
- La muestra estimada y la vista previa KDP real deben demostrar relevancia, diferencia y utilidad, pero no ocultar instrucciones esenciales para forzar la continuidad.

## Fuentes y evidencia

- Preferir fuentes primarias, organismos públicos, normas y literatura revisada por pares cuando corresponda.
- Registrar autor/entidad, título, URL o identificador, fecha, fecha de consulta, afirmación respaldada y limitaciones.
- Evitar cifras sin contexto, fuentes secundarias débiles y citas de memoria.
- No usar reseñas de clientes como evidencia factual ni fabricar testimonios.

## Estilo y terminología

- Mantener una hoja de estilo por libro con grafías, mayúsculas, números, unidades, términos sensibles y decisiones recurrentes.
- Mantener una hoja de estilo y glosario por idioma, con equivalencias enlazadas y decisiones regionales documentadas.
- Usar lenguaje centrado en la persona y evitar estigmatización.
- Explicar términos especializados en la primera aparición.
- Marcar temporalmente elementos pendientes como `[VERIFY]`, `[SOURCE]`, `[EDITOR]` o `[DESIGN]`; no pueden quedar en exportaciones finales.

## Dirección visual

Desde el libro 004, la dirección artística y la evaluación comercial de cubiertas se rigen por `COVER_ART_DIRECTION.md`. La psicología del color se usa como hipótesis contextual —género, mercado, cultura y contraste—, nunca como regla universal ni como promesa de aprendizaje o venta. La abstracción geométrica debe expresar una idea pertinente; no sustituye por defecto un concepto visual reconocible.

- Enfoque de negocios/desarrollo personal: navegación clara, lectura por bloques y ejercicios diferenciados sin apariencia de presentación corporativa.
- Cada recurso debe declarar antes de diseñarse una función primaria: comprensión, retención, aplicación, síntesis, navegación, actividad, interés pertinente o continuidad narrativa. Un recurso sin función demostrable se elimina o permanece como texto.
- La evidencia científica orienta decisiones, pero no garantiza comprensión, recuerdo, conducta ni ventas: las representaciones verbales y no verbales deben ser complementarias; los gráficos han de corresponder al contenido; y se reduce información visual ajena a la tarea.
- Los diagramas se reservan para relaciones, secuencias, comparaciones o decisiones que resulten más explícitas espacialmente. Mapas conceptuales requieren conceptos y relaciones etiquetadas; no se crean mapas densos, acrónimos forzados ni causalidades que el manuscrito no sostenga.
- Jerarquía, retícula, señalización, espacio en blanco, consistencia de iconos y ejemplos resueltos son técnicas profesionales sujetas a prueba contextual. Paleta, formas y motivos son propuestas creativas, no evidencia de eficacia.
- No hay cuotas de ilustraciones ni cadencias basadas en Fibonacci, números primos u otras proporciones presentadas como ciencia. La distribución responde a la necesidad real, la complejidad, la relación con el texto, la reutilización y el coste.
- Legibilidad antes que decoración; máximo sistema tipográfico controlado y fuentes con licencia documentada.
- EPUB Kindle: reflowable, semántico y adaptable a preferencias del lector.
- PDF de impresión: paginado 6 × 9, con control de márgenes, sangrado, viudas, huérfanas y resolución.
- No depender solo del color; proporcionar texto alternativo útil para imágenes informativas.
- Probar también en escala de grises y, cuando corresponda, contraste mínimo de 4,5:1 para texto normal, 3:1 para texto grande y contraste suficiente de los objetos gráficos necesarios. El texto esencial debe seguir siendo texto real siempre que el formato lo permita.
- Las cubiertas finales deben corresponder a una fuente PSD reproducible con capas reales, texto nativo y compatibilidad comprobada en Photopea conforme a `FINAL_DELIVERY_STANDARD.md`.
- Usar únicamente tipografías con licencia comercial registrada; no redistribuir archivos de fuente cuando la licencia no lo permita.
- Cubierta, subtítulo, descripción, apertura y método deben prometer la misma clase de experiencia; la coherencia visual no autoriza ampliar la promesa del contenido.

## Archivos y versiones

- Nombres en minúsculas cuando no sean documentos canónicos; usar versiones explícitas para entregables, por ejemplo `interior-print-v0.3.pdf`.
- No usar nombres ambiguos como `final-final`.
- Los archivos en `exports/en-US/` y `exports/es/` son derivados y deben registrar la versión del manuscrito que los originó; la edición es también registra la versión del maestro en-US fuente.
- Un recurso no entra en producción sin registro de licencia y procedencia.
- Los entregables cerrados usan exclusivamente los nombres contractuales definidos en `FINAL_DELIVERY_STANDARD.md`; las versiones se registran en su manifiesto o hash, no se añaden al nombre final exigido.
- La autoría canónica procede del `BOOK_BRIEF.md` del libro o, en su ausencia, de `EDITORIAL.local.md`, y debe coincidir entre brief, metadatos, interior y cubiertas.


## Norma permanente de investigación para Amazon Ads

Desde el libro 004, el especialista de marketing aplica `editorial/AMAZON_ADS_RESEARCH.md` y entrega un único `AMAZON_ADS.md` por idioma y marketplace. La selección prioriza intención de compra y compatibilidad con el libro, investiga cada mercado de forma independiente y distingue evidencia observable de inferencia comercial. No traduce listas automáticamente, no inventa métricas o ASIN, no duplica términos por concordancia y no crea campañas ni entregables auxiliares.
