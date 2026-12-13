# Control de calidad

## Arquitectura de control editorial

El control combina cuatro capas que no se sustituyen entre sí:

1. **Análisis ejecutable:** señales deterministas de estructura, repetición, concentración, distribución, legibilidad aproximada, terminología, marcadores y referencias mediante `tools/editorial_quality/analyze_manuscript.py` y un perfil versionado.
2. **Evaluación semántica independiente:** lectura del manuscrito canónico exacto con la rúbrica de `templates/SEMANTIC_EDITORIAL_REVIEW_TEMPLATE.md`. No recibe puntuaciones anteriores cuando sea posible; cualquier contaminación de contexto se registra.
3. **Revisión externa o humana:** evidencia adicional y aceptación reservada al propietario; una valoración externa histórica no se presenta como prueba ejecutada por el sistema.
4. **Postvalidación:** nueva ejecución de controles afectados y una revisión integral sobre el hash corregido.

El analizador no detecta autoría por IA ni decide calidad. Los umbrales son señales por idioma, género, audiencia y tipo de contenido. Índices, referencias, ejercicios, tablas, glosarios y texto narrativo deben poder excluirse o compararse por separado.

## Gates y ciclos de corrección

- Durante la escritura: comprobar estructura, marcadores, términos y repeticiones al cerrar cada bloque significativo. Esto reduce retrabajo pero no sustituye la revisión completa.
- Al cerrar el manuscrito: congelar versión/hash, ejecutar análisis completo y evaluación semántica.
- Criterio inicial de Book 001: puntuación ponderada `>= 8.5`, cada dimensión aplicable `>= 8.0` y cero críticos. Las dimensiones N/A se justifican y los pesos restantes se normalizan.
- Si falla: preservar la versión, abrir hallazgos, corregir localmente y postvalidar. Máximo inicial: tres ciclos; superar el máximo requiere decisión humana, no una cuarta corrección automática.
- Se prohíben reemplazos masivos sin lectura contextual, contenido de relleno y cambios destinados solo a mejorar métricas.
- Traducción, diseño y maquetación permanecen bloqueados hasta superar el gate y obtener las aprobaciones humanas aplicables.

La rúbrica de Book 001 pondera: estructura 10%, utilidad 15%, desarrollo 10%, originalidad 10%, seguridad/veracidad 10%, naturalidad 15%, conexión 10%, variedad 10% y valor comercial 10%. Cada hallazgo incluye ubicación, evidencia, severidad, impacto, corrección, confianza y limitación.

Los controles de `READER_CONNECTION_METHOD.md` se anidan en esas nueve dimensiones: no crean una segunda puntuación ponderada ni duplican mérito. La apertura/progresión corresponde a estructura; valor temprano a utilidad; desarrollo progresivo a desarrollo; diferenciación a originalidad; afirmaciones y escenas a seguridad; técnica no visible a naturalidad; reconocimiento a conexión; variación funcional a variedad; y coherencia de promesa/muestra a valor comercial. Cambiar pesos o umbrales requiere aprobación.

## Resultado posible

- **Aprobado:** no existen defectos bloqueantes ni condiciones pendientes.
- **Aprobado con condiciones:** solo observaciones menores documentadas con responsable y plazo.
- **Rechazado:** hay errores de contenido, derechos, accesibilidad, formato, metadatos o KDP que impiden avanzar.

## Contenido

- [ ] El alcance coincide con el brief aprobado.
- [ ] El índice y el orden de capítulos coinciden con el manuscrito.
- [ ] No faltan párrafos, ejercicios, notas, imágenes, créditos ni llamadas.
- [ ] No quedan marcadores `[VERIFY]`, `[SOURCE]`, `[EDITOR]` o `[DESIGN]`.
- [ ] No hay promesas clínicas, diagnóstico o consejo médico presentado como tratamiento.
- [ ] Título, subtítulo, autor y demás metadatos coinciden en cubierta, interior y ficha.
- [ ] El perfil del lector separa evidencia, hipótesis e inferencias; no inventa motivos, prevalencias ni experiencias de autor.
- [ ] La apertura entrega reconocimiento, diferencia y valor temprano sin invalidación, diagnóstico ni persuasión visible.
- [ ] Cada promesa y anticipación material tiene una resolución localizada en el registro canónico.
- [ ] Los ejemplos y escenas son representativos, útiles y honestos; lo hipotético no se presenta como testimonio.
- [ ] Las versiones mínimas preceden o acompañan a las completas cuando la carga cognitiva lo exige.
- [ ] La estimación de muestra KDP registra método y limitaciones; la vista previa real queda pendiente hasta existir el formato exacto.
- [ ] Cubierta, descripción, muestra, método e interior son coherentes y no exageran el resultado ofrecido.

## Verificación y derechos

- [ ] Cada afirmación verificable importante tiene fuente y veredicto.
- [ ] Las fuentes existen, respaldan la afirmación y tienen fecha de consulta.
- [ ] No hay contenido copiado ni semejanza excesiva con obras existentes.
- [ ] Cada imagen, fuente, icono y ornamento tiene procedencia y licencia registradas.
- [ ] Se determinó si cada componente de IA es generado o asistido y se preparó la declaración KDP aplicable.

## Edición y accesibilidad

- [ ] La edición en-US usa inglés estadounidense consistente y su hoja de estilo.
- [ ] La edición es usa español neutro internacional natural y su hoja de estilo.
- [ ] Jerarquía de títulos lógica y no dependiente solo del aspecto visual.
- [ ] Enlaces descriptivos, orden de lectura lógico y texto alternativo en imágenes informativas.
- [ ] Contraste, tamaño de texto, longitud de línea y espaciado permiten lectura prolongada.
- [ ] La gramática correcta no se confundió con naturalidad; se revisaron tono, cadencia, conexión, variedad y carga cognitiva.
- [ ] Las repeticiones útiles del método se distinguieron de saturación, redundancia semántica y fórmulas administrativas.
- [ ] Existe evidencia cuantitativa reproducible y evaluación semántica sobre el mismo hash.

## Recursos visuales interiores

- [ ] Cada recurso tiene ID, función primaria, capítulo, contenido/texto fuente, formato, idioma, estado, procedencia y licencia en el registro común.
- [ ] La relación representada coincide con el manuscrito y no añade causalidad, eficacia, prioridad o promesa no aprobadas.
- [ ] El recurso mejora una decisión, secuencia, comparación, síntesis, actividad o navegación; si el texto semántico funciona mejor, no se rasteriza.
- [ ] La jerarquía guía la lectura, la densidad es apropiada para la audiencia y no hay señales, iconos, colores o adornos que compitan con la acción principal.
- [ ] El color no es el único portador de significado; la versión en escala de grises y el contraste aplicable son legibles.
- [ ] Texto esencial permanece editable y, en EPUB, como texto real siempre que sea posible. Las imágenes informativas tienen texto alternativo conciso y una equivalencia lineal cuando el diagrama lo exige.
- [ ] La variante es conserva significado y función, fue recompuesta para su longitud y no contiene recortes ni reducción tipográfica impropia.
- [ ] Se inspeccionó el archivo o render real en el formato y tamaño de destino; una respuesta exitosa de Canva no sustituye esa inspección.
- [ ] No hay artefactos, texto deformado, objetos cortados, elementos demasiado finos, fondos transparentes imprevistos ni pérdida de legibilidad en miniatura.
- [ ] El recurso no imita estrechamente una obra, marca o estilo vivo; todos los activos tienen licencia y clasificación de IA documentadas.

Para el piloto visual de Book 001, cada muestra se puntúa de 0 a 10 en fidelidad/precisión, utilidad, claridad/carga cognitiva, jerarquía/estética funcional, legibilidad/accesibilidad, coherencia editorial, adaptación lingüística/formato y acabado técnico. El criterio inicial es media `>= 8,5`, cada criterio aplicable `>= 8,0` y cero defectos críticos. Las puntuaciones necesitan evidencia localizada y no sustituyen la aprobación humana. Cambiar este perfil requiere registro; no se mezcla con la puntuación del manuscrito.

## Traducción y localización

- [ ] Se identifica la versión exacta del maestro en-US usada como fuente.
- [ ] Partes, capítulos, ejercicios, tablas, notas, llamadas y referencias están completos y en el mismo orden aprobado.
- [ ] No existen omisiones ni contenido añadido sin justificación registrada.
- [ ] Significado, tono, intención y nivel de exigencia se conservan.
- [ ] Idiomas, referencias culturales, ejemplos, unidades y terminología fueron localizados cuando correspondía.
- [ ] El glosario es coherente y la lectura española no contiene calcos poco naturales.
- [ ] Título, cubierta, descripción y metadatos corresponden al interior de esa edición.
- [ ] La clasificación real de IA, traductor y colaboradores están documentados.
- [ ] Los cambios posteriores del maestro fueron evaluados y propagados.

## EPUB Kindle

- [ ] EPUB reflowable con navegación funcional y metadatos completos.
- [ ] Sin posiciones absolutas innecesarias ni saltos pensados como página impresa.
- [ ] Imágenes adaptables y optimizadas.
- [ ] El archivo exacto abre, convierte y se visualiza correctamente en Kindle Previewer, sin errores de conversión; la estructura, navegación y activos se comprueban también de forma determinista.
- [ ] La inspección nativa es representativa y puntual. No requiere capturas masivas, una imagen por página ni repetir dispositivos o tamaños cuando no existe una incidencia concreta.

## DOCX maestro de intercambio

- [ ] Estilos de Word semánticos, índice actualizable y saltos controlados.
- [ ] Sin formato manual frágil ni objetos flotantes innecesarios.
- [ ] Idioma y propiedades del documento correctos.
- [ ] El archivo exacto abre en Word, permite edición y no presenta errores estructurales. No se exige renderizar ni capturar cada página.

## PDF de tapa blanda

- [ ] Tamaño de página, sangrado y márgenes corresponden a la configuración aprobada.
- [ ] El PDF final exacto, identificado por SHA-256, superó una validación geométrica automatizada del 100 % de sus páginas con cero infracciones en el área segura aplicable.
- [ ] La validación examinó texto y espacios, imágenes, vectores, líneas, bordes, anotaciones, cajas PDF, recortes, transformaciones y rotaciones; los objetos técnicos no imprimibles se distinguieron de los elementos visibles.
- [ ] La primera página no muestra número; las pares lo sitúan abajo a la izquierda y las impares abajo a la derecha, con anclaje exterior fijo, crecimiento hacia el interior y holgura adicional sobre el mínimo de KDP.
- [ ] Páginas individuales, orientación uniforme, fuentes incrustadas e imágenes suficientes para impresión.
- [ ] Viudas, huérfanas, ríos, cortes, páginas accidentales y numeración revisados.
- [ ] Preflight automatizado de tamaño, fuentes, imágenes, seguridad, estructura y geometría real, más muestreo visual puntual cuando aporte evidencia nueva. KDP Print Previewer y la prueba física corresponden a la etapa de publicación del propietario y no bloquean la entrega local; una comprobación estructural correcta no sustituye la geometría.
- [ ] La cubierta usa la plantilla de KDP generada con el recuento final de páginas.

## Cubiertas y fuentes PSD

### Gate artístico y comercial (V2 — `editorial-cover-review`)

Antes o de forma independiente al gate técnico, auditar la versión final exacta de cada cubierta (portada frontal, contraportada, cubierta completa y miniaturas a 100, 150 y 250 px) mediante `.agents/skills/editorial-cover-review/SKILL.md` contra `COVER_ART_DIRECTION.md` (V2) y las referencias pertinentes de `editorial/cover-references/REFERENCE_INDEX.md`.

El revisor independiente no recibe puntuaciones previas del diseñador y verifica primero las **13 causas de rechazo automático** de `COVER_ART_DIRECTION.md` §9 (palabras cortadas o fuera de zona segura, título ilegible, jerarquía deficiente, imagen desconectada, vacío sin intención artística, tipografía diminuta, contraportada ilegible, plantilla rechazada repetida, identidad copiada de otro libro, ausencia de foco dominante, guías visibles, desajuste PSD/exportación o incumplimiento KDP). Un defecto crítico **no** se compensa con una media elevada. Si falla, emitir instrucciones visuales y medibles concretas.

El aprobado artístico-comercial y el aprobado técnico son independientes: la cubierta solo supera control de calidad cuando ambos constan como aprobados.

- [ ] `PORTADA_EDITABLE.psd` y `CUBIERTA_EDITABLE.psd` abren sin errores en Photopea.
- [ ] Fondo, imágenes, elementos, título, subtítulo, autora, contraportada, lomo, código de barras, plantilla y guías están separados y organizados cuando correspondan.
- [ ] Título, subtítulo, autora, contraportada y lomo son texto nativo editable; no están rasterizados.
- [ ] La imagen principal puede sustituirse sin reconstruir el diseño y es independiente del fondo.
- [ ] Las capas de guía y plantilla están bloqueadas u ocultables y no aparecen en los archivos finales.
- [ ] Las fuentes tienen nombre, versión, procedencia y licencia comercial registrados; no se distribuyen contra licencia.
- [ ] Se realizaron cambios de prueba de texto, estilo, posición, color e imagen, y una reexportación desde Photopea.
- [ ] `PORTADA.jpg` corresponde visualmente a `PORTADA_EDITABLE.psd`.
- [ ] `CUBIERTA_COMPLETA.pdf` corresponde visualmente a `CUBIERTA_EDITABLE.psd`.

## Contenido A+ y recursos comerciales

Aplicable como gate obligatorio desde el proyecto 003 y siempre por separado para `en-US` y `es`:

- [ ] Se verificaron y fecharon las especificaciones oficiales vigentes de KDP antes de producir.
- [ ] El paquete identifica hasta cinco módulos, su orden, justificación por género, copy, imágenes, textos alternativos, dimensiones, instrucciones y marketplaces.
- [ ] Las imágenes finales son JPG o PNG RGB, tienen la dimensión exacta del módulo, pesan menos de 2 MB y alcanzan el objetivo de 300 ppp sin pixelación artificial; no hay GIF ni animación.
- [ ] Se comprobó legibilidad móvil, contraste, texto pequeño, recortes, solapamientos y previsualización de escritorio/móvil.
- [ ] El A+ usa muestras y beneficios reales del libro; no inventa testimonios, estadísticas, resultados, credenciales, premios ni afirmaciones clínicas.
- [ ] No contiene precios, descuentos, promociones, opiniones de compradores, llamadas de compra, urgencia, garantías, información de envío, contacto externo, enlaces, QR ni comparaciones con competidores.
- [ ] Los gráficos comparativos, si existen, incluyen únicamente libros de la propia cuenta KDP y datos verificables.
- [ ] El texto alternativo describe la imagen y resulta útil para lectores de pantalla; no se usa como depósito de keywords.
- [ ] Activos, fuentes, licencias, procedencia, clasificación de IA, fuente editable y archivo final están registrados.
- [ ] Cada pieza supera impacto visual, calidad artística, diferenciación, coherencia con el género, conexión emocional responsable, claridad de propuesta, fidelidad al libro y adecuación al marketplace.
- [ ] Una pieza técnicamente correcta pero comercialmente mediocre fue corregida o sustituida; no se aprueba por mera ausencia de errores técnicos.
- [ ] Un archivo final listo para cargar acompaña cada imagen requerida; los enlaces a Canva son solo trazabilidad.

Flyers, banners, mockups e imágenes promocionales complementarios se evalúan con la misma rúbrica cuando se producen. Cada variante debe tener canal y finalidad definidos. El vídeo es opcional, se valida como pieza comercial independiente y nunca se presenta como formato A+.

## Paquete contractual final

- [ ] Existen los tres archivos exactos de `KINDLE/` y los cinco de `PRINT_ON_DEMAND/` exigidos por `FINAL_DELIVERY_STANDARD.md`.
- [ ] `INTERIOR.pdf` es la versión final aprobada y su recuento real coincide con `CONFIGURACION_IMPRESION.docx`.
- [ ] `PLANTILLA_KDP.png` procede del calculador oficial con los parámetros de esta edición.
- [ ] Dimensiones, lomo, sangrado, zonas seguras y reserva de código de barras coinciden con la plantilla oficial.
- [ ] Las imágenes alcanzan el objetivo de 300 PPI efectivos al tamaño final.
- [ ] El PDF final no contiene guías, plantilla, marcas de corte, barras de color ni elementos auxiliares.
- [ ] Se registraron pruebas reales, hashes/versiones, incidencias e intervención humana.
- [ ] Existe autorización aplicable —humana o general registrada— para trasladar la edición a la raíz de entrega elegida por el usuario.
- [ ] Desde el proyecto 003, existe `MARKETING/A_PLUS/A_PLUS_PACKAGE.md` y todos los archivos finales enumerados para esta edición.

## Validación eficiente y evidencia visual

Priorizar validadores deterministas, apertura nativa y muestras pequeñas justificadas. Quedan fuera del flujo Paint, el portapapeles, las capturas página por página, la generación de imágenes individuales de páginas, los contact sheets repetidos y la automatización gráfica sin una incidencia concreta. Las evidencias antiguas pueden conservarse como historial no contractual, pero no se regeneran ni condicionan futuros cierres. Una captura puntual solo se admite para aislar un defecto real y debe registrarse como excepción.

## Cierre

El responsable de calidad registra archivo, hash o versión, pruebas, incidencias, correcciones y decisión en el informe de cada idioma bajo `quality/`. Las lecciones reutilizables se registran en `EDITORIAL_ISSUES_AND_LESSONS.md` y se clasifican como universales, lingüísticas, de género, audiencia o excepción. Cualquier cambio posterior invalida las pruebas afectadas; un cambio de páginas o configuración de impresión invalida además la plantilla y la cubierta completa. Una prueba pendiente nunca se marca como superada. Véanse `TRANSLATION_AND_LOCALIZATION.md` y `FINAL_DELIVERY_STANDARD.md`.


## Control de Amazon Ads desde el libro 004

Para cada edición e idioma, control de calidad debe confirmar sobre el archivo final exacto:

- existe un solo `AMAZON_ADS.md` en la raíz contractual y no hay entregables publicitarios paralelos;
- contiene exactamente las cuatro secciones y el formato definidos en `editorial/AMAZON_ADS_RESEARCH.md`;
- las palabras clave se investigaron para ese idioma y marketplace, son comercialmente pertinentes, no están duplicadas ni separadas por concordancia;
- las negativas son relevantes y no contradicen las palabras clave positivas;
- cada ASIN tiene diez caracteres, marketplace y título, y fue verificado contra una ficha real del formato y público compatibles; si no fue posible verificarlo, se omitió;
- las fuentes son breves, reales y trazables, incluidas las investigaciones internas reutilizadas;
- no se presentan como hechos volúmenes, ventas, CPC, demanda o posicionamiento no observados;
- el documento no es una guía de campañas, no sustituye las siete palabras clave de publicación KDP y no implica creación, activación, pujas ni gasto.

La comprobación estructural se ejecuta con `tools/editorial_quality/validate_amazon_ads.py`; su resultado no sustituye la revisión semántica independiente.
