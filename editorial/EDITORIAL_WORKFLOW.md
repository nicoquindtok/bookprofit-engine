# Flujo editorial obligatorio

## Capacidades y acceso a herramientas externas

Al iniciar una producción, comprobar una vez las capacidades autorizadas del agente: lectura y escritura local, comandos, ejecución de aplicaciones, navegador, interfaz gráfica, conectores, permisos y herramientas requeridas por los formatos elegidos. Distinguir lo instalado en la computadora de lo accesible al agente. Usar el mecanismo nativo de permisos de Codex, Antigravity o Claude Code; no eludir restricciones.

Cuando haga falta una aplicación, consultar primero rutas, configuración y registros de ejecución previos; comprobar si ya está abierta y, en Windows, la ruta del ejecutable del proceso cuando los permisos lo permitan. Verificar una vez si puede ejecutarse en el entorno autorizado. Si falla el acceso a una instalación existente, solicitar el permiso específico o la ruta al usuario y realizar como máximo una comprobación adicional. No confundir un fallo de permisos con una aplicación ausente.

Kindle Previewer solo se requiere para ediciones Kindle. Si no está instalado, informar que Amazon lo ofrece gratuitamente y pedir autorización para descargarlo e instalarlo desde la [página oficial de Kindle Previewer](https://kdp.amazon.com/en_US/help/topic/G202131170), verificada el 14 de diciembre de 2026. Si no puede instalarse automáticamente, ofrecer el enlace oficial para instalación manual. Si no hay acceso gráfico compatible, ofrecer al usuario la inspección visual manual y registrar qué parte realizó realmente. La validación pendiente afecta solo a los EPUB; las etapas independientes continúan. No reinstalar ni buscar repetidamente. La validación funcional se rige por `FINAL_DELIVERY_STANDARD.md`.

## Estados

Cada fase utiliza uno de estos estados: `no iniciada`, `en curso`, `en revisión`, `aprobada`, `bloqueada`. Solo puede comenzar una fase dependiente cuando sus entradas estén aprobadas. Las excepciones deben quedar registradas.

En proyectos con autorización general registrada, el resultado puede ser `auto-approved`: significa que una transición rutinaria superó controles previamente autorizados, no que el propietario emitió una nueva aprobación individual. El registro debe indicar política habilitante, versión/hash, controles, fecha, resultado y limitaciones. Una transición automática queda prohibida si implica publicación, gasto adicional, instalación, cambio contractual/político, operación destructiva, riesgo grave, fallo crítico pendiente, agotamiento de ciclos o imposibilidad de cumplir un entregable obligatorio.

## Las 14 fases

| # | Fase | Entregable mínimo | Control de salida |
|---:|---|---|---|
| 1 | Investigación comercial | Reutilizar evidencia vigente y autorizada cuando exista; descubrir oportunidades mediante investigación actual por idioma y mercado según `METODOLOGIA_EDITORIAL_CONTENIDO/01_INVESTIGACION_COMERCIAL.md` | Evidencia trazable; sin datos ni candidatos inventados |
| 2 | Validación de oportunidad | Evaluación del coste integral, rentabilidad potencial y formato según la evidencia de mercado | **Selección autónoma ordinaria (`auto-approved`); excepción humana solo si consumo/riesgo extraordinario** |
| 3 | Definición del público objetivo | Perfil primario, problemas, expectativas, exclusiones | **Autonomía editorial ordinaria bajo `AGENTS.md`** |
| 4 | Título y subtítulo | Opciones justificadas por idioma y comprobaciones de coherencia/marcas | **Autonomía editorial ordinaria salvo riesgo marcario relevante** |
| 5 | Estructura e índice | Índice anotado, objetivos por capítulo y extensión | **Autonomía editorial ordinaria bajo `AGENTS.md`** |
| 6 | Escritura del manuscrito | Borrador completo original en el maestro en-US o idioma maestro aprobado; señales incrementales registradas | **Aprobación humana para cerrar redacción** |
| 7 | Verificación de afirmaciones y fuentes | Registro de afirmaciones con veredicto y citas | Cero afirmaciones críticas sin verificar |
| 8 | Edición, corrección y localización | Maestro editado mediante evaluación independiente, corrección localizada y postvalidación; después, traducción/localización y corrección independiente | **Gate cuantitativo/semántico superado y aprobación humana del maestro y de cada edición lingüística** |
| 9 | Diseño de portada | Dirección artística, 2–3 conceptos distintos, producción de JPG Kindle y PDF de cubierta según formato, pruebas reales a 100/150/250 px y auditoría independiente | Gates artístico-comercial V3 y técnico KDP superados por separado sobre los archivos finales |
| 10 | Diseño y maquetación interior | Plan visual funcional, registro común de recursos, sistema visual y maquetas por formato/idioma; numeración exterior reflejada con primera página sin número | **Autoridad vigente y control de calidad por formato/idioma** |
| 11 | Exportación EPUB y PDF | Archivos por idioma derivados del maestro Markdown; guía DOCX bilingüe única; cubierta impresa posterior al interior final | Exportación reproducible y paquete conforme a FINAL_DELIVERY_STANDARD.md |
| 12 | Validación técnica y visual | Geometría automatizada del 100 % del PDF interior, EPUB y archivos gráficos finales, guía y comparación bilingüe | Cero infracciones geométricas y cero bloqueos locales abiertos; KDP Print Previewer y prueba física se realizan al publicar |
| 13 | Preparación comercial para KDP | Recomendaciones de metadatos, descripción, categorías, keywords y checklist por edición/mercado | **Paquete de recomendaciones completo; decisiones finales y publicación reservadas al propietario** |
| 14 | Marketing editorial | Desde el proyecto 003: paquete A+ completo e independiente por idioma; recursos gráficos complementarios proporcionados al libro; vídeo opcional | **A+ supera QA comercial/técnico y se incluye en la entrega. Publicación, publicidad y difusión permanecen reservadas al propietario** |

### Investigación y fuentes de oportunidades

La investigación parte de la metodología comercial canónica y de fuentes actuales. Reutiliza candidatos o análisis previos solo si existen, son accesibles, están autorizados y conservan vigencia; un banco privado puede servir de segunda opinión con permiso del propietario, nunca como dependencia, evidencia de demanda ni aprobación previa. Compara géneros, públicos y formatos según señales de mercado, sin imponer temas, títulos ni un número fijo de candidatos. Distingue BSR, puntuaciones, valoraciones y reseñas observadas de las estimaciones justificadas de ventas y rentabilidad; compara también precios, categorías, saturación, diferenciación y coste integral de producción.

Amazon, YouTube, redes sociales y otras fuentes públicas pueden aportar señales actuales, pero la viralidad se separa de la demanda editorial demostrada. Antes de recomendar una oportunidad se verifican demanda, competencia, diferenciación, viabilidad, derechos de autor, marcas, licencias, originalidad y riesgo de confusión por mercado. No se reproducen personajes protegidos ni variaciones confundibles: los productos, universos y personajes deben ser originales. Extensión, estructura, metodología, idiomas y formatos se deciden según el producto comercial; no se fuerza Kindle ni una edición adicional cuando el formato no sea funcional. Esta consulta no modifica ni reabre los proyectos 001 y 002.

## Flujo documental

1. `BOOK_BRIEF.md` fija alcance y metadatos canónicos.
2. Investigación y registros alimentan planificación; no se copian hechos sin referencia.
3. El índice aprobado controla el manuscrito maestro.
4. El perfil del lector, enfoque narrativo y registro de promesas amplían los planes existentes conforme a `READER_CONNECTION_METHOD.md`; no constituyen un sistema paralelo.
5. Edición y corrección trabajan sobre versiones identificadas del maestro.
6. La edición es se deriva de una versión aprobada y congelada del maestro en-US; registra traducción y cambios conforme a `TRANSLATION_AND_LOCALIZATION.md`.
7. EPUB y PDF son derivados por idioma del maestro Markdown; la única guía DOCX reúne la información de publicación bilingüe.
8. La herramienta gráfica elegida consume briefs y recursos aprobados, pero no conserva la única copia de texto o metadatos.
9. Cada visual parte de texto aprobado, función explícita y registro común; se selecciona el tipo más simple que preserve significado y se prepara primero una muestra representativa.
10. La muestra pasa inspección visual y control de fidelidad, accesibilidad, formato e idioma antes de escalar. Las correcciones son localizadas y, tras tres intentos fallidos sobre el mismo defecto, se detiene la automatización y se solicita revisión humana.
11. El informe de calidad enlaza exactamente las versiones validadas, reconcilia promesas y documenta la muestra estimada.
12. El PDF interior aprobado fija el recuento real con el que se calculan las dimensiones y el lomo conforme a KDP; la plantilla oficial solo se consulta temporalmente si hace falta.
13. El PDF final de impresión se valida geométricamente en todas sus páginas y se reconcilia por hash con la entrega; la vista previa local del EPUB se limita a apertura, conversión y visualización nativa. KDP Print Previewer y la prueba física se documentan como acciones de publicación del propietario.
14. Solo el paquete contractual validado y aprobado se traslada a la raíz de entrega elegida por el usuario.

Desde el proyecto 003, el paquete contractual incorpora `MARKETING/A_PLUS/` por edición. La selección de hasta cinco módulos se justifica por género, promesa y activos reales; no se fuerza una plantilla uniforme. Los proyectos 001 y 002 no se modifican ni se reabren por esta ampliación. Flyers, banners, mockups e imágenes promocionales se producen solo con una finalidad comercial documentada. El vídeo se evalúa por proyecto y nunca bloquea la entrega.

### Filosofía creativa EBOOK SUCCESS desde el libro 005

Desde el libro 005, la comprensión del lector, el concepto editorial, el título, la planificación, la investigación de historias humanas, la escritura creativa, las analogías y metáforas, las ideas memorables, la revisión emocional y narrativa, el desenlace y la descripción comercial aplican editorial/ebook-success.md mediante .agents/skills/ebook-success/SKILL.md. La filosofía se adapta por género con criterio literario y complementa READER_CONNECTION_METHOD.md; no crea una rúbrica, una cuota narrativa ni un gate paralelo. Los libros 001–004 no se modifican por esta incorporación.

## Ramificación bilingüe obligatoria

Para el libro 001, el maestro en-US `1.0.0-rc3` fue aceptado mediante APR-011 y la producción restante fue autorizada mediante APR-012. La traducción es puede comenzar desde ese hash congelado. Un cambio posterior del maestro activa análisis de impacto y actualización de la edición española. Diseño, exportación, metadatos y QA avanzan en ramas separadas por idioma y requieren gates independientes; tras superarlos, APR-012 permite la transición rutinaria automática.

## Regla de cambios

Un cambio posterior a una aprobación que afecte promesa, título, estructura, afirmaciones, portada, paginación o metadatos reabre el control correspondiente. Si cambia el recuento de páginas o cualquier parámetro de impresión, quedan invalidados el lomo, la cubierta completa y sus pruebas; se recalculan las dimensiones. No se considera aprobado por arrastre.

## Ciclo de calidad del manuscrito

`redacción → versión/hash congelados → análisis ejecutable → evaluación semántica independiente → corrección localizada → postvalidación → aprobación humana`.

El máximo inicial es tres ciclos de corrección. Cada ciclo conserva la versión anterior, registra hallazgos y vuelve a ejecutar los controles afectados. Los controles incrementales durante redacción no sustituyen el ciclo completo final. Traducción y trabajo gráfico quedan bloqueados si el manuscrito no supera el gate o conserva críticos.

En cada ciclo se revisan también nuevas promesas, preguntas abiertas, ejemplos, orden mínimo/completo y transiciones. Al cierre se realiza lectura integral y, cuando sea técnicamente posible, reevaluación independiente sin puntuaciones previas. Los conteos de preguntas o fórmulas son señales; no prueban conexión ni retención.

## Ciclo de producción visual

`texto aprobado → función y registro → selección del medio → dirección de arte → muestra representativa → inspección real → corrección localizada → variantes por idioma/formato → QA integral → decisión conforme a la autoridad vigente`.

La producción no comienza por una cuota de imágenes. Se prueba primero el recurso de mayor riesgo o mayor capacidad de representar el método. Ninguna herramienta gráfica decide afirmaciones, jerarquía metodológica ni texto; ejecuta un brief versionado. Un cambio de contenido reabre los visuales dependientes y un cambio de dimensiones, paginación o impresión reabre sus pruebas técnicas. La validación no genera capturas por página ni usa Paint o portapapeles; se apoya en comprobaciones deterministas, apertura nativa y muestras puntuales justificadas. El A+ aplica `READER_CONNECTION_METHOD.md` y copywriting sin fingir control psicológico, testimonios, urgencia, resultados ni promesas no demostradas.


## Entregable Amazon Ads desde el libro 004

La fase de marketing y entrega debe producir, para cada idioma y marketplace, un único `AMAZON_ADS.md` en la raíz contractual de la edición terminada. La investigación y el formato se rigen exclusivamente por `editorial/AMAZON_ADS_RESEARCH.md` y por la skill compartida `.agents/skills/amazon-ads-research/SKILL.md`. Se reutiliza primero la evidencia comercial existente y solo se hacen consultas complementarias; cada idioma se investiga de forma independiente.

Este paso no autoriza crear o activar campañas, contratar herramientas, establecer pujas ni generar archivos publicitarios adicionales. Los libros 001, 002 y 003 permanecen fuera de esta obligación salvo instrucción posterior expresa.
