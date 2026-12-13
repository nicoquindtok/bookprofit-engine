# Flujo editorial con Canva

## Alcance

Canva puede utilizarse para:

- portadas, contraportadas y cubiertas completas;
- ilustraciones, diagramas, infografías, mapas mentales, cuadros sinópticos y recursos gráficos interiores educativos o narrativos;
- plantillas reutilizables;
- desde el proyecto 003, imágenes de Contenido A+, banners, flyers, mockups y recursos promocionales con finalidad comercial documentada.

El manuscrito maestro, las fuentes, las licencias y los metadatos canónicos permanecen en el repositorio. Canva es una herramienta de diseño derivada, no la fuente de verdad editorial.

Cada libro comparte identidad visual entre en-US y es, pero mantiene diseños o variantes lingüísticas identificables para portada, cubierta completa, recursos interiores y marketing. Desde el proyecto 003, las imágenes A+ son obligatorias y se entregan como archivos finales por idioma; un enlace de Canva nunca las sustituye. Las piezas complementarias se producen en proporción a la necesidad comercial. Véase `TRANSLATION_AND_LOCALIZATION.md`.

## Estado de integración

La conexión MCP oficial fue verificada de nuevo el 29 de noviembre de 2026 mediante seis operaciones reales de lectura. Se comprobaron búsqueda de diseños/plantillas, listado de Brand Kits, lectura de un diseño y su página, y consulta de dataset. El inventario completo y la distinción entre herramientas disponibles y probadas se mantienen en `../CANVA_CAPABILITIES.md`.

## Responsabilidades y criterio de selección

- Codex y los responsables editoriales fijan función, contenido, jerarquía, formato, idioma, accesibilidad, licencia y criterios de aceptación.
- Desde el proyecto 003, Canva Pro es la herramienta preferente para A+ y recursos gráficos comerciales. Si no está disponible o no alcanza el estándar, se utiliza otra herramienta autorizada sin instalar dependencias ni generar gastos adicionales.
- Canva ejecuta producción gráfica dentro del brief aprobado. La disponibilidad de una herramienta no equivale a que su resultado sea apto, editable, exportable o aprobado.
- Se usa el medio más simple que preserve la relación: texto semántico para listas/formularios, tabla para comparaciones exactas, diagrama para secuencias/decisiones y una imagen solo cuando añade información que el texto no comunica con igual claridad.
- Dual coding, multimedia learning, carga cognitiva y señalización son fundamentos con condiciones, no garantías. La paleta, motivos, formas y ritmo visual son decisiones creativas sujetas a inspección.
- No se insertan imágenes decorativas, casas idealizadas, metáforas engañosas, acrónimos forzados ni gráficos que inventen causalidad. No existe una cuota de imágenes por capítulo.

## Flujo obligatorio

1. Aprobar el brief editorial, el texto que aparecerá y el objetivo de la pieza.
2. Registrar dimensiones, formato, canal, accesibilidad, recursos y restricciones KDP.
3. Verificar que cada imagen, fuente, icono y elemento tenga licencia compatible.
4. Preparar conceptos y aplicar la autoridad vigente; una autorización general puede habilitar producción y control interno trazable.
5. Crear una versión nueva o plantilla identificable; nunca modificar un diseño existente sin autorización explícita.
6. Registrar `design_id`, título, enlace, kit/plantilla, activos, licencias y versión del brief.
7. Revisar visualmente contraste, legibilidad, ortografía, zonas seguras, sangrado y coherencia de metadatos.
8. Exportar por un mecanismo comprobado y validar el archivo fuera de Canva.
9. Revisar por idioma desbordamientos, cortes, saltos, ortografía, legibilidad en miniatura y correspondencia con metadatos.
10. Crear o convertir la fuente editable conforme a `FINAL_DELIVERY_STANDARD.md`; comprobar en Photopea que sus capas y textos son realmente editables.
11. Registrar resultado, reintentos, tiempo observable, operaciones Canva y cualquier consumo reportado; no estimar créditos que el conector no exponga.

## Contenido A+ desde el proyecto 003

- Antes de diseñar, verificar las especificaciones oficiales vigentes de KDP y registrar fecha, URL, módulos seleccionados, idioma y tiendas objetivo.
- Amazon permite actualmente elegir entre 17 módulos y utilizar hasta cinco por diseño. La selección depende del género y puede incluir banner, propuesta de valor, conexión con la necesidad, beneficios, muestras reales, mockups, metodología, información complementaria y comparación entre libros propios.
- Cada edición conserva su propio copy, orden, textos alternativos, imágenes y marketplaces. No se obtiene la variante española mediante reemplazo automático de texto.
- Exportar JPG o PNG RGB con las dimensiones exactas del módulo. Como regla operativa conservadora, cada archivo queda por debajo de 2 MB, con objetivo de 300 ppp; no se admiten GIF ni imágenes animadas. Si una página oficial presenta límites distintos, se aplica el más restrictivo hasta nueva verificación.
- Los fondos del módulo de superposición se preparan sin texto incrustado cuando Amazon ofrece el cuadro de texto nativo. Las muestras interiores usan fragmentos reales, legibles y fieles al libro.
- Quedan prohibidos precios, descuentos, promociones, opiniones de compradores, urgencia o actualidad efímera, llamadas como «compre ahora», garantías, contacto externo, enlaces, QR, envíos, comparaciones con competidores y afirmaciones clínicas o comerciales no justificadas. Los gráficos comparativos solo pueden incluir libros de la propia cuenta KDP.
- Previsualizar en escritorio y móvil antes de cerrar el paquete. La carga, aplicación a ASIN y envío a aprobación son acciones del propietario.

Fuentes oficiales consultadas el 29 de noviembre de 2026: [Ejemplos del Contenido A+](https://kdp.amazon.com/es_ES/help/topic/GCKLH8V7ULLD5EXY), [Pautas de contenido](https://kdp.amazon.com/es_ES/help/topic/G4WB7VPPEAREHAAD) y [Crear Contenido A+](https://kdp.amazon.com/es_ES/help/topic/G8EP5W6H9CY7T8GS).

## Restricciones técnicas actuales

- No se presupone exportación MCP a EPUB, DOCX o PDF: esas herramientas no forman parte del inventario observado de 37 operaciones.
- No se presupone exportación MCP a PSD por capas: no aparece en el inventario observado ni se ha comprobado una ruta que conserve capas y texto nativo.
- EPUB se producirá desde el manuscrito maestro mediante un proceso externo futuro y se validará con Kindle Previewer.
- DOCX se producirá desde el manuscrito maestro mediante un proceso externo futuro con estilos semánticos.
- El PDF de impresión se producirá mediante un motor de maquetación futuro y se verificará contra KDP; Canva puede aportar cubierta y recursos, no sustituye esa validación.
- No se implementan scripts de exportación en esta fase.
- Canva no sustituye `PORTADA_EDITABLE.psd` ni `CUBIERTA_EDITABLE.psd`. La ruta técnica se investigará posteriormente y solo se declarará implementada tras abrir, editar y reexportar un archivo real en Photopea.

## Créditos y cambios

- `generate_image`, `generate_design`, `create_design`, video y otras operaciones generativas no se ejecutan sin advertencia de coste y aprobación humana.
- Autofill está expuesto, pero no se ejecutó; tampoco se encontraron plantillas de marca con campos rellenables.
- Copiar, editar, combinar, mover, redimensionar o crear diseños son mutaciones y requieren autorización explícita.
- Un resultado visual nunca se considera final solo porque una llamada haya completado: necesita inspección humana.
- Los diagramas simples no usan `generate_image`. Si el conector solo ofrece una vía generativa para crear la pieza, se detiene y se solicita autorización específica de crédito o se emplea una alternativa reproducible aprobada.
- No se crean redimensiones ni variantes sin canal, módulo, marketplace o finalidad comercial definida. Si Canva no está disponible o no alcanza el estándar, se usa una herramienta autorizada y se conserva la misma trazabilidad.

## Producción audiovisual opcional

Las guías de producción Remotion están disponibles, pero el 29 de noviembre de 2026 no se detectó un proyecto Remotion ni el paquete de runtime en las dependencias compartidas. Por tanto, no se declara producción ejecutable hasta que un proyecto futuro disponga de herramientas autorizadas sin instalación adicional o el propietario autorice expresamente su provisión. Cuando sea viable, puede reutilizar portada, recursos interiores, beneficios, copy e identidad aprobados para vídeos breves. El vídeo no forma parte de A+ —Amazon no admite imágenes animadas en este flujo—, no bloquea la entrega y no se renderiza, publica ni difunde sin autorización. No se contratan servicios ni se asumen gastos adicionales.

## QA visual y variantes

Cada pieza se revisa en su tamaño real y, cuando corresponda, en miniatura, escala de grises, impresión y vista Kindle. El control cubre fidelidad al manuscrito y al método, comprensión sin explicación oral, jerarquía, densidad, ortografía, contraste, orden de lectura, texto alternativo, ausencia de artefactos, licencia y correspondencia entre fuente editable y salida.

La edición española no se obtiene reemplazando texto sin revisión. Conserva la función y el significado, pero ajusta longitud, saltos, jerarquía y terminología. Los archivos, IDs o variantes y evidencias se mantienen separados por idioma y formato.

Antes de producción en serie se valida una muestra representativa. La corrección se limita al defecto localizado y se vuelve a inspeccionar; tras tres intentos fallidos sobre el mismo defecto, se pausa la automatización y se escala a revisión humana. La aceptación de la muestra no sustituye el QA integral del conjunto.

## Plantillas reutilizables futuras

Una plantilla editorial deberá definir campos, zonas seguras, dimensiones, tipografías/licencias, paleta, variantes, formato de exportación y responsable. Primero se probará con contenido ficticio o aprobado; después se documentará el esquema para Autofill si existen campos compatibles.

Para variantes bilingües se identificarán como campos variables título, subtítulo, texto de contraportada, llamadas y nombres de ejercicios. Autofill solo se evaluará cuando exista una plantilla compatible y autorización. Imágenes y composición pueden compartirse, pero cada idioma necesita ajuste manual de tipografía y distribución. La cubierta impresa se crea después del interior final, se calcula por edición con su recuento real de páginas y utiliza su plantilla oficial KDP; nunca se reutiliza el mismo lomo por suposición.

Los activos, fuentes, versiones y licencias se registran. La autoría registrada en `BOOK_BRIEF.md` o, en su ausencia, en `EDITORIAL.local.md` debe coincidir entre metadatos, interior y cubierta. Las guías o la plantilla oficial pueden conservarse en capas bloqueadas y ocultables del PSD, pero no se exportan en el JPG o PDF final.


## Dirección artística de cubiertas desde el libro 004

La autoridad metodológica para cubiertas es `COVER_ART_DIRECTION.md`. Canva es opcional: se usa la mejor herramienta realmente disponible y autorizada, sin instalar servicios, contratar planes ni consumir créditos sin permiso. Antes de producir una cubierta completa se comparan dos o tres conceptos breves y se selecciona uno. Si se genera arte, se produce sin texto cuando corresponda y se conservan por separado arte o fondo, elementos decorativos y texto para la composición editable; Photopea se usa principalmente para componer y verificar la editabilidad del PSD.

La cubierta seleccionada se comprueba a 100, 150 y 250 px y a tamaño original, con una comparación acotada frente a competidores pertinentes. Las pruebas se documentan en el informe de calidad existente, sin capturas masivas ni un entregable adicional. Esta regla no modifica las cubiertas 001–003.
