# Estándar permanente de entrega final

**Estado:** obligatorio y aprobado; simplificado por instrucción del propietario el 14 de diciembre de 2026.
**Autoría canónica:** la de BOOK_BRIEF.md o, si falta, la de EDITORIAL.local.md.

Este documento es la **única fuente de verdad del contrato de producción y entrega**. Los libros y paquetes históricos no se modifican retroactivamente. Se producen solo los formatos comerciales pertinentes a cada género y libro; los archivos de trabajo y las fuentes internas necesarias permanecen dentro del motor.

## Ruta canónica y unidad de entrega

La raíz de trabajo es la que contiene este motor; la raíz de entrega del propietario se obtiene exclusivamente de EDITORIAL.local.md. Si falta o no admite escritura, se informa y se detiene el traslado, sin elegir otro destino. Cada edición lingüística tiene sus archivos, metadatos, paginación y cubierta propios.

Para un libro bilingüe con Kindle y tapa blanda, la estructura final es:

    <raíz de entrega>/<id-del-libro>/
    ├── GUIA_DE_PUBLICACION.docx
    ├── en-US/
    │   ├── AMAZON_ADS.md
    │   ├── KINDLE/LIBRO.epub
    │   ├── KINDLE/PORTADA.jpg
    │   ├── PRINT_ON_DEMAND/INTERIOR.pdf
    │   ├── PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf
    │   └── MARKETING/A_PLUS/A_PLUS_PACKAGE.md + IMAGES/<imágenes finales>
    └── es/
        └── (la misma estructura, producida y validada independientemente)

Si el libro es exclusivamente impreso, se omite KINDLE/ y se producen solo los archivos de impresión y los recursos comerciales pertinentes. Los formatos se adaptan al género y a la decisión editorial aprobada. AMAZON_ADS.md rige desde el libro 004 y A+ desde el 003, sin reabrir proyectos anteriores.

Los manuscritos maestros Markdown y las fuentes internas de metadatos se conservan en producción. **No se producen como obligación contractual** PSD editables, manuscritos Word, plantillas KDP PNG, configuración de impresión DOCX separada, guía Markdown ni informes administrativos de entrega. No se trasladan informes técnicos, hashes, logs, auditorías ni manifiestos a la carpeta comercial final. Las herramientas gráficas pueden usar archivos de trabajo temporales cuando ayuden a crear los JPG y PDF definitivos; su editabilidad no es un gate. Canva, Photopea, Photoshop, generadores de imágenes y herramientas gráficas locales son opciones según disponibilidad y autorización, no dependencias contractuales.

## Guía de publicación única

GUIA_DE_PUBLICACION.docx es el único Word de entrega y reúne, para ambas ediciones, título, subtítulo, autoría, descripción comercial completa, siete palabras clave KDP por idioma, categorías y precios recomendados, configuración Kindle, configuración de impresión, declaración de IA según el proceso real, derechos de publicación, ubicación de A+, e identificación de cada archivo que se carga en KDP. Por idioma registra tamaño de corte, papel, tinta/color interior, sangrado, páginas reales, acabado, encuadernación, ISBN o decisión pendiente, precio recomendado, interior PDF y cubierta PDF. Las decisiones finales de publicación, precio, ISBN, categorías y palabras clave corresponden al propietario. La guía debe conservar integridad estructural, organización, legibilidad y correspondencia con los archivos finales; si hay un visualizador disponible puede hacerse una revisión breve. Abrirla en Microsoft Word es opcional y su ausencia no bloquea la entrega.

## Fuentes, licencias y correspondencia

El manuscrito maestro y los metadatos canónicos permanecen fuera de las imágenes. Los archivos JPG, PDF, EPUB y A+ se derivan de esas fuentes y deben coincidir entre sí por edición. Solo se usan fuentes, imágenes y otros activos con derechos compatibles y procedencia registrada. No se exige conservar ni entregar una fuente gráfica editable particular. Canva, Photopea u otra herramienta pueden usarse si están disponibles y autorizadas; no constituyen requisitos de entrega.

## Paquete obligatorio de Contenido A+

Desde el proyecto 003, `A_PLUS_PACKAGE.md` debe registrar por edición:

- fecha y enlaces de la verificación oficial de KDP;
- género, objetivo comercial y justificación de los módulos seleccionados;
- identificación y orden recomendado de hasta cinco módulos;
- textos listos para copiar y pegar y texto alternativo descriptivo de cada imagen;
- nombre, formato, dimensiones, peso, resolución y espacio de color de cada archivo final;
- relación con muestras, mockups, beneficios, metodología o libros propios representados;
- marketplaces e idiomas recomendados e instrucciones de carga;
- activos, licencias, clasificación de IA y procedencia;
- resultado del control comercial, técnico, móvil y de políticas.

Las imágenes se entregan como JPG o PNG RGB, con dimensión exacta del módulo, menos de 2 MB por archivo como límite operativo conservador y objetivo de 300 ppp. No se admiten GIF ni otras imágenes animadas. Antes de cada producción se vuelven a comprobar [ejemplos de módulos](https://kdp.amazon.com/es_ES/help/topic/GCKLH8V7ULLD5EXY), [pautas de contenido](https://kdp.amazon.com/es_ES/help/topic/G4WB7VPPEAREHAAD) e [instrucciones de creación](https://kdp.amazon.com/es_ES/help/topic/G8EP5W6H9CY7T8GS), porque Amazon puede modificar módulos, dimensiones, límites o tiendas.

La entrega A+ no autoriza su carga o publicación. Aplicar contenido a ASIN, enviarlo a aprobación, activar publicidad o difundir piezas fuera del repositorio permanece bajo responsabilidad del propietario. Los vídeos son opcionales, se mantienen fuera de A+ y nunca bloquean el cierre editorial.

## Interior, cubierta y dimensiones de impresión

El PDF interior final exacto fija el recuento real. Después se fijan encuadernación, tamaño de corte, tinta, papel, dirección de lectura, sangrado y acabado; se obtienen las dimensiones y el lomo con el calculador oficial KDP o el procedimiento técnico vigente que aplique sus especificaciones. Una plantilla oficial puede consultarse temporalmente si resulta imprescindible, pero no se genera, almacena ni entrega como producto obligatorio. Un cambio en interior o parámetros de impresión invalida las dimensiones, la cubierta y sus controles afectados.

CUBIERTA_COMPLETA.pdf es una sola página continua con contraportada, lomo y portada. Debe tener las dimensiones físicas correctas, sangrado exterior de 0,125 in cuando corresponda, texto y elementos esenciales dentro del área segura, reserva de código de barras, resolución efectiva adecuada y fuentes incrustadas cuando el formato y la licencia lo permitan. El lomo lleva texto solo si KDP lo permite y cabe con seguridad. El PDF final no contiene guías, plantilla, marcas de corte ni barras de color. PORTADA.jpg conserva la jerarquía y legibilidad aprobadas para Kindle. Se validan ambos archivos finales reales, no una fuente editable.

El interior impreso supera la validación geométrica automatizada del 100 % de las páginas del PDF exacto: cajas, rotación, coordenadas de objetos y numeración, cero infracciones; primera página sin número, pares abajo a la izquierda e impares abajo a la derecha. Se reconcilian hash, páginas, configuración de la guía y dimensiones de la cubierta. Se comprueban por separado el gate artístico-comercial V3 y el gate técnico KDP de las cubiertas.

Referencias operativas: editorial/KDP_REQUIREMENTS.md, editorial/COVER_ART_DIRECTION.md, https://kdp.amazon.com/cover-templates y https://kdp.amazon.com/en_US/help/topic/G201953020.

## Puerta de calidad y traslado

Antes de trasladar una edición se comprueban nombres y presencia de los archivos exigibles según formatos, integridad del EPUB y apertura/conversión/visualización del archivo exacto en Kindle Previewer, JPG Kindle, PDF interior y cubierta, geometría completa de impresión, dimensiones y zonas seguras, coherencia de autoría, título, promesa, metadatos, derechos, Ads, A+ y guía. La guía DOCX se valida estructuralmente y contra el paquete final. Un control no ejecutado queda pendiente; no se declara aprobado por una señal automatizada aislada.

La validación documental no usa Paint, portapapeles, capturas página por página ni inspecciones visuales masivas. Cada EPUB definitivo recibe una conversión en Kindle Previewer y una inspección de hasta cinco pantallas en una vista Kindle representativa: portada, inicio, interior, elemento gráfico si existe y tramo final; se prueba la navegación en esa misma sesión. Se revisan los errores y avisos disponibles. Solo ante un defecto se corrige el EPUB afectado y se repite una vez su validación. La validación estructural completa no sustituye la conversión real. Cada PDF interior recibe análisis geométrico de todas las páginas y, si aporta evidencia, una muestra visual de hasta cinco páginas; la cubierta se inspecciona completa. No se guardan capturas de rutina. KDP Print Previewer, prueba física, declaración manual de IA y decisiones finales de publicación corresponden al propietario y no sustituyen los controles locales aplicables. El traslado requiere el contrato completo y la autorización vigente, humana o general registrada.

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
