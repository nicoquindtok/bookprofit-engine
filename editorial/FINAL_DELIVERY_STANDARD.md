# Estándar permanente de entrega final

**Estado:** obligatorio y aprobado  
**Vigencia:** 28 de noviembre de 2026  
**Última actualización:** 1 de diciembre de 2026  
**Autoría canónica:** la registrada en `BOOK_BRIEF.md` para el libro o, en su ausencia, la predeterminada en `EDITORIAL.local.md`.

Este documento define el contrato mínimo de entrega para cada edición lingüística de cada libro. Complementa los requisitos editoriales, de localización, Canva, control de calidad y Amazon KDP. Ningún libro puede trasladarse a la raíz de entrega elegida por el usuario si no cumple este estándar y no dispone de autorización aplicable, incluida una autorización general registrada con control interno trazable.

## Ruta canónica de entrega final (fuente de verdad única)

- **Ubicación de trabajo editorial:** la carpeta que contiene este motor es la raíz de trabajo para metodologías, skills, herramientas, plantillas y proyectos en desarrollo (`books/`).
- **Ubicación exclusiva de entrega final:** cada usuario elige la raíz de entrega durante el primer arranque. Todo libro terminado y aprobado se entrega únicamente en `<raíz de entrega>/<id-del-libro>/<idioma>/`, manteniendo íntegra la estructura contractual de carpetas y archivos de cada edición.
- **Regla compartida:** Codex, Claude Code, Antigravity y cualquier herramienta o flujo de entrega deben reutilizar la ubicación elegida por ese usuario y pasarla mediante los parámetros de ubicación ya existentes. Este contrato define la estructura y los controles, sin fijar una ruta o unidad para nuevos usuarios. La elección del propietario actual se conserva en `EDITORIAL.local.md`.
- **Bloqueo ante indisponibilidad:** si la raíz elegida no existe o no permite escritura, informar del problema y detener la entrega. Nunca utilizar otra ubicación como destino alternativo automático.

## Unidad de entrega

Cada idioma es una edición independiente. `en-US` y `es` deben tener sus propios archivos, metadatos, recuento real de páginas, plantilla KDP, cubierta completa y evidencias de validación. Desde el proyecto 003, cada edición incluye además su paquete A+ independiente. Esta ampliación no altera ni reabre los proyectos 001 y 002. No se reutilizan dimensiones de cubierta ni ancho de lomo entre ediciones por suposición.

La estructura obligatoria de cada libro terminado en `<raíz de entrega>/<id-del-libro>/` es:

```text
<id-del-libro>/
├── GUIA_DE_PUBLICACION.docx
├── en-US/
│   ├── AMAZON_ADS.md
│   ├── KINDLE/                  (cuando el contrato incluya eBook)
│   │   ├── LIBRO.epub
│   │   ├── PORTADA.jpg
│   │   └── PORTADA_EDITABLE.psd
│   ├── PRINT_ON_DEMAND/
│   │   ├── INTERIOR.pdf
│   │   ├── CUBIERTA_COMPLETA.pdf
│   │   ├── CUBIERTA_EDITABLE.psd
│   │   ├── PLANTILLA_KDP.png
│   │   ├── CONFIGURACION_IMPRESION.docx
│   │   └── <Manuscrito-Editable>.docx
│   └── MARKETING/
│       └── A_PLUS/
│           ├── A_PLUS_PACKAGE.md
│           └── IMAGES/
│               └── <archivos finales JPG o PNG enumerados en A_PLUS_PACKAGE.md>
└── es/
    └── (estructura equivalente independiente en español)
```

Los nombres, mayúsculas y extensiones son contractuales. `GUIA_DE_PUBLICACION.docx` se entrega en la raíz del libro con la información completa para publicar ambas ediciones en Amazon KDP. La rama `MARKETING/A_PLUS/` es obligatoria desde el proyecto 003; `AMAZON_ADS.md` por idioma es obligatorio desde el proyecto 004.

### Separación permanente de documentación interna y entrega final

- **La raíz de entrega elegida por el usuario es el catálogo comercial de productos terminados:** debe contener **exclusivamente** archivos comerciales y editoriales útiles para el propietario (`GUIA_DE_PUBLICACION.docx`, `AMAZON_ADS.md`, Contenido A+, manuscritos editables, EPUB, portadas, cubiertas, PSD, interiores PDF y archivos de configuración de impresión).
- **La documentación interna permanece en `books/<id>/` bajo la raíz del motor:** informes de calidad (`INFORME_CALIDAD.md`, `QUALITY_REPORT.md`), manifiestos técnicos (`MANIFIESTO_ENTREGA.md`, `MANIFEST.json`), hashes, registros de auditoría, logs, diagnósticos y resultados de validaciones se conservan internamente en la raíz del motor y **no** se entregan en la raíz de entrega elegida por el usuario. Esta separación no reduce la obligación de ejecutar todos los controles de calidad vigentes.

## Fuente de verdad y correspondencia visual

- El manuscrito maestro y los metadatos canónicos permanecen fuera de Canva y de los PSD.
- `PORTADA_EDITABLE.psd` es la fuente reproducible de `PORTADA.jpg`.
- `CUBIERTA_EDITABLE.psd` es la fuente reproducible de `CUBIERTA_COMPLETA.pdf`.
- Los archivos finales deben regenerarse desde su fuente editable aprobada y corresponder visualmente con ella. No se mantienen composiciones paralelas divergentes.
- Canva puede aportar el concepto, la composición o activos registrados, pero no se presume que su MCP produzca un PSD por capas.
- Cada recurso visual interior debe poder vincularse con su ID, texto fuente aprobado, variante lingüística, fuente editable, activo/licencia y salida final. Un archivo de Canva o una imagen aplanada no sustituye esa trazabilidad.
- Cada imagen comercial debe vincularse con módulo/canal, idioma, marketplace, copy aprobado, texto alternativo, dimensiones, fuente editable, activos/licencias y salida final. Un enlace de Canva no sustituye el archivo listo para cargar.

## Paquete obligatorio de Contenido A+

Desde el proyecto 003, `A_PLUS_PACKAGE.md` debe registrar por edición:

- fecha y enlaces de la verificación oficial de KDP;
- género, objetivo comercial y justificación de los módulos seleccionados;
- identificación y orden recomendado de hasta cinco módulos;
- textos listos para copiar y pegar y texto alternativo descriptivo de cada imagen;
- nombre, formato, dimensiones, peso, resolución y espacio de color de cada archivo final;
- relación con muestras, mockups, beneficios, metodología o libros propios representados;
- marketplaces e idiomas recomendados e instrucciones de carga;
- activos, licencias, clasificación de IA y fuente editable;
- resultado del control comercial, técnico, móvil y de políticas.

Las imágenes se entregan como JPG o PNG RGB, con dimensión exacta del módulo, menos de 2 MB por archivo como límite operativo conservador y objetivo de 300 ppp. No se admiten GIF ni otras imágenes animadas. Antes de cada producción se vuelven a comprobar [ejemplos de módulos](https://kdp.amazon.com/es_ES/help/topic/GCKLH8V7ULLD5EXY), [pautas de contenido](https://kdp.amazon.com/es_ES/help/topic/G4WB7VPPEAREHAAD) e [instrucciones de creación](https://kdp.amazon.com/es_ES/help/topic/G8EP5W6H9CY7T8GS), porque Amazon puede modificar módulos, dimensiones, límites o tiendas.

La entrega A+ no autoriza su carga o publicación. Aplicar contenido a ASIN, enviarlo a aprobación, activar publicidad o difundir piezas fuera del repositorio permanece bajo responsabilidad del propietario. Los vídeos son opcionales, se mantienen fuera de A+ y nunca bloquean el cierre editorial.

## Requisitos de los PSD

Ambos PSD deben abrirse y editarse realmente en Photopea sin reconstruir el diseño. No se acepta una imagen aplanada, un PSD de una sola capa ni texto rasterizado presentado como editable.

Cuando correspondan al diseño, las capas deben estar separadas, nombradas, ordenadas y agrupadas, como mínimo, en:

- fondo sin título ni texto incrustado;
- imagen principal independiente, preferiblemente como objeto inteligente cuando el flujo lo permita;
- imágenes secundarias independientes;
- elementos gráficos y ornamentos;
- título con texto nativo editable;
- subtítulo con texto nativo editable;
- nombre de autoría registrado para el libro, con texto nativo editable;
- texto de contraportada con texto nativo editable;
- texto del lomo con texto nativo editable, solo si KDP lo permite;
- reserva del código de barras;
- referencia de la plantilla oficial de KDP;
- guías de corte, sangrado y zonas seguras.

Las capas de plantilla y guías deben ser identificables, bloqueables y ocultables. Nunca pueden aparecer en `PORTADA.jpg` ni en `CUBIERTA_COMPLETA.pdf`.

La prueba de Photopea debe confirmar que una persona puede cambiar título, subtítulo, fuente, tamaño, posición, color, imágenes, contraportada, lomo y visibilidad de guías, y volver a exportar sin reconstruir la cubierta. El informe registrará versión del archivo probado, resultado, incidencias y cualquier intervención humana.

## Fuentes y licencias

- Solo se emplean fuentes con licencia comercial compatible y disponibilidad razonable para el flujo elegido.
- Se registra nombre exacto, versión, procedencia, licencia, condiciones de incrustación y sustituciones autorizadas.
- Una fuente no se redistribuye junto al PSD si su licencia lo prohíbe.
- Antes de la entrega se comprueba que Photopea conserva el texto editable y que la ausencia de una fuente no altera silenciosamente el diseño.
- El PDF final debe incorporar las fuentes cuando el formato y su licencia lo permitan, de acuerdo con KDP.

## Dependencia obligatoria del interior final

`CUBIERTA_EDITABLE.psd`, `CUBIERTA_COMPLETA.pdf`, `PLANTILLA_KDP.png` y `CONFIGURACION_IMPRESION.docx` solo pueden cerrarse después de aprobar `INTERIOR.pdf`.

El proceso obligatorio es:

1. Finalizar y validar el interior de la edición al tamaño de corte real.
   La validación incluye el 100 % de las páginas del PDF final exacto: cero objetos visibles fuera del área segura, numeración física consecutiva, primera página sin número, pares abajo a la izquierda, impares abajo a la derecha y crecimiento de cifras hacia el interior.
2. Obtener del PDF el recuento real de páginas; no usar estimaciones del manuscrito.
3. Fijar encuadernación, tamaño de corte, tinta, papel, dirección de lectura, sangrado y acabado.
4. Introducir esos datos en el [calculador oficial de cubiertas de KDP](https://kdp.amazon.com/cover-templates).
5. Descargar la plantilla oficial correspondiente y conservar su referencia PNG como `PLANTILLA_KDP.png`.
6. Construir la cubierta sobre esas dimensiones y zonas, sin fijar manualmente un lomo estimado.
7. Exportar el PDF final sin plantilla, guías, marcas de corte, barras de color ni elementos auxiliares.
8. Validar el PDF y registrar la decisión conforme a la autoridad vigente.

Si cambia el interior, el recuento de páginas, el papel, la tinta, el tamaño, el sangrado o la encuadernación, la plantilla y la cubierta quedan invalidadas. Deben recalcularse y repetirse todas las pruebas afectadas.

## Requisitos técnicos de la cubierta impresa

- Un único PDF continuo con contraportada, lomo y portada.
- Dimensiones físicas exactas tomadas de la plantilla generada para esa edición.
- Imágenes con resolución efectiva objetivo de 300 PPI al tamaño final.
- Sangrado de `0,125 in` (`3,2 mm`) en bordes exteriores según KDP.
- Texto y elementos esenciales dentro de las zonas seguras de la plantilla.
- Reserva de código de barras libre o código suministrado conforme a la configuración aprobada.
- Texto en el lomo solo cuando el número de páginas lo permita; debe respetar el margen de seguridad de KDP.
- Fuentes incrustadas, transparencias aplanadas y ausencia de seguridad en el PDF final cuando corresponda.
- Sin marcas de corte, barras de color, texto de plantilla ni guías visibles en el PDF final.

La referencia operativa vigente se mantiene en `KDP_REQUIREMENTS.md` y debe volver a comprobarse antes de la producción. Fuentes principales: [Create a Paperback Cover](https://kdp.amazon.com/en_US/help/topic/G201953020) y [KDP Cover Calculator](https://kdp.amazon.com/cover-templates).

## Contenido mínimo de CONFIGURACION_IMPRESION.docx

El documento debe identificar, como mínimo:

- libro, edición, idioma, mercado, autora y versión;
- archivo y versión o hash del interior aprobado;
- recuento real de páginas;
- encuadernación, tamaño de corte, tinta, papel, sangrado, dirección de lectura y acabado;
- ancho del lomo y dimensiones totales devueltas por el calculador oficial;
- fecha, URL y parámetros usados para descargar la plantilla;
- tratamiento del código de barras;
- fuentes, versiones y licencias;
- imágenes y resolución efectiva mínima observada;
- versiones de los PSD y archivos finales asociados;
- resultados de validación técnica, visual y Photopea; las comprobaciones de KDP realizadas en publicación se registran después;
- autorizaciones aplicables, acciones reservadas a publicación y limitaciones pendientes.

## Puerta de calidad y traslado

Antes de mover una edición a la raíz de entrega elegida por el usuario, el responsable de calidad debe registrar:

- presencia y nombres exactos de todos los archivos;
- SHA-256 del interior final y reporte geométrico coincidente, con el 100 % de páginas analizadas y cero infracciones;
- numeración de impresión correcta, incluidos los cambios de dígitos y cualquier página en blanco añadida para completar un pliego;
- dimensiones físicas, recuento de páginas y resolución efectiva;
- capas independientes, organización y texto editable de los PSD;
- apertura, edición y reexportación real en Photopea;
- correspondencia visual entre cada PSD y su JPG o PDF final;
- uso de la plantilla oficial correcta para esa edición;
- zonas seguras, sangrado, reserva de código de barras y lomo;
- ausencia de guías y elementos auxiliares en archivos finales;
- coincidencia de cubierta, interior y metadatos;
- licencias de fuentes, imágenes y demás activos;
- inspección real de los recursos visuales informativos, sus equivalentes accesibles y sus variantes por idioma/formato;
- desde el proyecto 003, paquete A+ completo por edición, archivos finales presentes, módulos/copy/alt/dimensiones reconciliados y QA comercial/técnico superado;
- autorización final aplicable, humana o general registrada.

Una comprobación no ejecutada se marca como pendiente; nunca como superada. El traslado representa un estado editorial, no una simple copia de archivos.

La validación local no utiliza Paint, portapapeles, capturas página por página, imágenes individuales de cada página ni inspecciones visuales masivas repetidas. DOCX se valida mediante apertura en Word, editabilidad e integridad estructural; EPUB mediante apertura, conversión y visualización en Kindle Previewer, complementadas con preflight determinista. KDP Print Previewer, la prueba física, la declaración de IA y las decisiones finales de precio, categorías, keywords e ISBN corresponden al propietario durante la publicación y no bloquean la entrega local.

## Estado de implementación

Actualizado el 29 de noviembre de 2026 para Book 001, sin modificar el contrato:

- existe una ruta local reproducible de PSD por capas con texto nativo editable;
- cuatro PSD exactos —portada y cubierta por idioma— superaron apertura, edición, reexportación y reapertura reales en Photopea;
- Canva MCP no expuso exportación PSD por capas ni exportación de archivos, por lo que Canva conserva fuentes editables de recursos interiores y la producción contractual usa la ruta local;
- existen interiores finales de 112 páginas en-US y 120 páginas es, con plantillas oficiales KDP independientes;
- tras el rechazo de rc1 por numeración fuera de margen, los interiores rc2 conservan 112/120 páginas y superan validación geométrica exacta en 232/232 páginas; las cubiertas y plantillas no fueron invalidadas porque la paginación no cambió;
- existe un paquete de entrega con los ocho archivos contractuales por idioma y validación local de integridad;
- Word abrió y permitió editar los DOCX finales exactos; Kindle Previewer 4.0.5 abrió y convirtió ambos EPUB exactos sin errores ni avisos registrados;
- KDP Print Previewer, pruebas físicas, declaración de IA y decisiones comerciales se conservan como acciones manuales de publicación, no como bloqueos de entrega;
- Book 001 puede trasladarse a la raíz de entrega configurada bajo APR-012 y la autorización posterior del propietario una vez superada la validación determinista final.

Ningún servicio de pago adicional ni dependencia nueva se incorporó para implementar este flujo.

## AMAZON_ADS.md desde el libro 004

Cada carpeta idiomática terminada debe incluir en su raíz exactamente un archivo `AMAZON_ADS.md`, al mismo nivel que sus carpetas contractuales de Kindle, impresión y marketing. Es obligatorio desde el libro 004; los libros 001, 002 y 003 conservan su contrato histórico salvo encargo posterior expreso.

El archivo se rige por `editorial/AMAZON_ADS_RESEARCH.md` y contiene únicamente, en este orden:

1. `## 1. PALABRAS CLAVE`
2. `## 2. PALABRAS CLAVE NEGATIVAS`
3. `## 3. ASIN DE COMPETIDORES`
4. `## 4. FUENTES CONSULTADAS`

No se aceptan archivos adicionales por concordancia, CSV, Excel, guías o tutoriales. La entrega se valida estructuralmente con `tools/editorial_quality/validate_amazon_ads.py` y semánticamente por control de calidad. Su presencia no autoriza crear o activar campañas ni efectuar gasto.

El gate de entrega exige un resultado estructural sin errores, investigación independiente para el idioma y marketplace, cero ASIN no verificados, cero métricas inventadas y coherencia con el libro, sus metadatos y su público.

## Dirección artística de cubiertas desde el libro 004

El informe de calidad existente debe identificar la versión exacta evaluada, el concepto seleccionado, las pruebas a 100, 150 y 250 px y a tamaño original, la puntuación de la rúbrica de `COVER_ART_DIRECTION.md` y los resultados separados de los gates artístico-comercial y técnico. No se añade un informe paralelo ni un archivo contractual nuevo; la cubierta solo es entregable cuando ambos gates están aprobados y corresponden a los archivos finales exactos. Esta regla no reabre las cubiertas 001–003.
