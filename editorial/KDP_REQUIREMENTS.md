# Requisitos vigentes de Amazon KDP

**Última verificación:** 30 de noviembre de 2026  
**Mercados de referencia:** Amazon.com (en-US), Amazon.es y Amazon.com.mx (es)  
**Regla:** volver a consultar estas fuentes antes de exportar y antes de publicar; KDP puede cambiar requisitos.

## Kindle eBook

- KDP admite DOC/DOCX y EPUB, entre otros formatos. Para contenido reflowable, este sistema prioriza EPUB como entrega Kindle y conserva DOCX como formato editable/intercambiable.
- El EPUB debe cumplir las Kindle Publishing Guidelines y validarse con Kindle Previewer antes de cargarse.
- Kindle Previewer abre EPUB y DOC/DOCX en inglés, permite comprobar tamaños de pantalla, orientación, fuente y compatibilidad con Enhanced Typesetting.
- MOBI no forma parte del flujo previsto.

Fuentes oficiales: [formatos de manuscrito eBook](https://kdp.amazon.com/en_US/help/topic/G200634390), [Kindle Previewer](https://kdp.amazon.com/en_US/help/topic/G202131170) y [rutas para publicar contenido Kindle](https://kdp.amazon.com/en_US/help/topic/G79CTKR8BX79E96L).

## Read Sample y muestra comercial

- En la consulta oficial del 29 de noviembre de 2026, Read Sample mostraba 10% para eBooks reflowable y de diseño fijo, 10% para eBooks Print Replica y 20% para paperback/hardcover.
- El editor no puede cambiar esos porcentajes. KDP permite ciertos ajustes de páginas de muestra para evitar spoilers, pero no se utilizarán para ocultar instrucciones esenciales o inflar artificialmente la continuidad.
- La disponibilidad y el comportamiento varían por formato y marketplace. La página oficial indicaba limitaciones de muestra impresa en algunos mercados; cuando existe una edición eBook vinculada, su muestra puede compartirse con la ficha impresa.
- Durante manuscrito se estima el rango por palabras solo para auditar relevancia, diferencia y valor temprano. No es una vista previa real: EPUB es adaptable y la muestra impresa depende de la paginación final.
- Antes de publicar, inspeccionar la vista previa exacta de cada edición/formato/marketplace y confirmar coherencia entre portada, descripción, apertura, método y contenido mostrado.

Fuente oficial: [Read Sample](https://kdp.amazon.com/en_US/help/topic/G200644250). Revalidar justo antes de publicación.

## Tapa blanda 6 × 9 pulgadas

KDP requiere dos archivos: interior y cubierta. El interior incluirá preliminares, cuerpo y finales; la cubierta incluirá contraportada, lomo y portada.

### Interior

- Formato final previsto: PDF de impresión con páginas individuales, no pliegos.
- Sin sangrado: página de `6 × 9 in` (`15,24 × 22,86 cm`).
- Con sangrado: página de `6,125 × 9,25 in` (`15,54 × 23,46 cm`); el sangrado se extiende `0,125 in` en borde superior, inferior y exterior.
- El sangrado interior solo se admite en archivos de formato fijo como PDF listo para imprimir.
- Mínimo general: 24 páginas; el máximo depende de tinta, papel y tamaño.
- Fuentes incrustadas; tamaño mínimo publicado: 7 pt.
- Imágenes: mínimo 300 DPI; KDP recomienda no superar 600 DPI para evitar problemas de procesamiento y mantener el archivo total por debajo de 650 MB.
- Paginación LTR: pares a la izquierda, impares a la derecha.
- Márgenes externos mínimos: `0,25 in` sin sangrado y `0,375 in` con sangrado.
- Medianil mínimo según páginas:

| Páginas | Medianil mínimo |
|---:|---:|
| 24–150 | 0,375 in |
| 151–300 | 0,5 in |
| 301–500 | 0,625 in |
| 501–700 | 0,75 in |
| 701–828 | 0,875 in |

El recuento final del proyecto determinará el medianil real. Fuentes oficiales: [Paperback Submission Guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950), [Set Trim Size, Bleed, and Margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) y [Format Your Paperback](https://kdp.amazon.com/en_US/help/topic/G201834190).

### Numeración y validación geométrica local

- La primera página no muestra número. Desde la página física 2, la secuencia es consecutiva.
- En lectura de izquierda a derecha, las páginas pares llevan el número abajo a la izquierda y las impares abajo a la derecha.
- El anclaje exterior es fijo: alineación izquierda en pares y derecha en impares. Los dígitos adicionales crecen hacia el interior; no se centra el número sobre un punto próximo al borde.
- La numeración conserva una holgura operativa adicional de `0,125 in` respecto del margen exterior e inferior mínimo de KDP, sin reducir la tipografía para resolver desbordamientos.
- Antes de cerrar una entrega, el PDF final exacto se analiza geométricamente en el 100 % de las páginas. El informe registra SHA-256, cajas PDF, rotación, página, objeto, texto cuando exista, coordenadas, límite, distancia y resultado.
- El control incluye caracteres y espacios, bloques de texto, imágenes, vectores, líneas, bordes, encabezados, pies, números y anotaciones imprimibles. En interiores con sangrado, el arte puede extenderse según la configuración, pero el texto permanece dentro del área segura.
- Deben existir regresiones para `9/10`, `99/100`, `109/110`, `199/200` y `999/1000`; las cifras altas se prueban sintéticamente sin producir libros artificialmente largos.

Fuentes oficiales verificadas el 30 de noviembre de 2026: [márgenes, sangrado y tamaño](https://kdp.amazon.com/es_ES/help/topic/GVBQ3CMEQW3W2VL6), [pautas para tapa blanda](https://kdp.amazon.com/es_ES/help/topic/G201857950) y [solución de problemas de formato y paginación](https://kdp.amazon.com/es_ES/help/topic/G201834260).

### Cubierta de impresión

- Un único PDF continuo: contraportada + lomo + portada.
- Sangrado obligatorio de `0,125 in` en todos los lados.
- El texto y los elementos esenciales de portada y contraportada deben quedar al menos `0,25 in` desde el borde exterior total de la cubierta. Con un sangrado de `0,125 in`, esto equivale a `0,125 in` dentro de la línea de corte. La plantilla oficial específica de la edición prevalece para zonas seguras, lomo y código de barras.
- Fuentes incrustadas, transparencias aplanadas y sin seguridad en el archivo entregado.
- Texto en lomo: KDP solo lo imprime con más de 79 páginas; dejar al menos `0,0625 in` entre texto y bordes del lomo.
- Si no se aporta código de barras, KDP lo coloca; la zona reservada debe mantenerse libre.
- Las dimensiones de cubierta y lomo se calculan solo después de aprobar el interior y fijar encuadernación, tamaño de corte, papel, tinta, dirección de lectura, sangrado y recuento real de páginas mediante el [KDP Cover Calculator](https://kdp.amazon.com/cover-templates).
- El calculador oficial permite descargar una guía PDF/PNG. La PNG específica de cada edición se conserva como `PLANTILLA_KDP.png` y se usa como referencia en una capa bloqueada y ocultable del PSD.
- No se acepta un ancho de lomo estimado, fijado manualmente ni reutilizado desde otro idioma.
- El PDF final no debe mostrar plantilla, guías, marcas de corte, barras de color ni texto auxiliar.
- Las imágenes de cubierta deben alcanzar al menos 300 DPI/PPI efectivos al tamaño final. Para impresión, KDP recomienda trabajar en CMYK y evitar colores directos o espacios de color mezclados.
- Si cambia el PDF interior, su recuento de páginas o cualquier parámetro de impresión, deben regenerarse la plantilla, el PSD, el PDF de cubierta y sus validaciones.

Fuentes oficiales: [Create a Paperback Cover](https://kdp.amazon.com/en_US/help/topic/G201953020) y [Paperback Submission Guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950).

## Cubierta Kindle

- Archivo TIFF o JPEG, RGB y menor de 50 MB.
- Tamaño ideal publicado: `1600 × 2560 px`; proporción recomendada aproximada `1:1,6`.
- Mínimo: `625 × 1000 px`; ningún lado debe superar 10.000 px.
- KDP indica 72 dpi para el archivo y recomienda una resolución de imagen mínima de 300 PPI para mejores resultados.

Fuente oficial: [criterios de cubierta eBook](https://kdp.amazon.com/en_US/help/topic/G200645690).

La entrega contractual conserva además `PORTADA_EDITABLE.psd`, que debe corresponder al JPEG y superar una prueba real de edición en Photopea. KDP no exige ese PSD: es un requisito interno permanente de reproducibilidad.

## Archivos contractuales por edición

Además de cumplir los formatos de carga de KDP, cada edición debe entregar los ocho archivos editoriales con nombres exactos definidos en `FINAL_DELIVERY_STANDARD.md`: tres bajo `KINDLE/` y cinco bajo `PRINT_ON_DEMAND/`. Desde el proyecto 003 se añade el paquete contractual `MARKETING/A_PLUS/` de cada idioma. `CONFIGURACION_IMPRESION.docx` registra los parámetros reales del calculador, la versión del interior y los resultados de validación.

Los PSD y `PLANTILLA_KDP.png` son fuentes de producción y evidencia interna; no se cargan como sustitutos de los archivos aceptados por KDP.

## Metadatos y ficha comercial

- El título, subtítulo, autor y serie deben coincidir entre metadatos, cubierta e interior cuando aparezcan.
- Título y subtítulo combinados deben tener menos de 200 caracteres.
- No incluir palabras clave repetitivas, promociones, ranking, URLs, referencias no autorizadas ni marcas engañosas en título/subtítulo.
- El mercado principal se configura por edición según el brief aprobado: Amazon.com para en-US y Amazon.es para es. Amazon.com.mx puede utilizarse para Kindle, pero no admite actualmente distribución KDP de tapa blanda o tapa dura.
- KDP permite elegir hasta tres categorías pertinentes según público y mercado.
- Las palabras clave deben describir con precisión el libro; no se usarán para manipular resultados.
- El eBook no necesita ISBN. La tapa blanda sí requiere ISBN salvo excepciones; puede usarse uno gratuito de KDP o uno propio coherente con el interior.
- Muchos metadatos quedan bloqueados o limitados después de publicar; deben aprobarse antes del envío.
- Las ediciones en-US y es utilizan fichas, archivos, identificadores, precios y metadatos independientes. Título, subtítulo, descripción, keywords y categorías se investigan por idioma; no se traducen automáticamente.

Fuentes oficiales: [Metadata Guidelines for Books](https://kdp.amazon.com/en_US/help/topic/G201097560), [Book Detail Resources](https://kdp.amazon.com/en_US/help/topic/G202105800) y [palabras clave](https://kdp.amazon.com/en_US/help/topic/G201298500).

## Costes y regalías de impresión verificados

Para tapa blanda de tamaño regular, tinta negra y papel crema/blanco, KDP aplica actualmente:

- Amazon.com, más de 110 páginas: `USD 1,00 + páginas × USD 0,012`.
- Amazon.de/es/fr/it/nl/ie/com.be, más de 110 páginas: `EUR 0,75 + páginas × EUR 0,012`.
- Los libros de 24–110 páginas usan solo el coste fijo correspondiente; la edición en-US de 112 páginas y la es de 120 ya utilizan la fórmula por página.
- Book 001 en-US: `1,00 + 112 × 0,012 = USD 2,344`, aproximadamente USD 2,34 tras redondeo.
- Book 001 es: `0,75 + 120 × 0,012 = EUR 2,19`.

En distribución estándar, la tasa vigente es 50% o 60% menos el coste de impresión. Amazon.com aplica 60% desde USD 9,99 y 50% hasta USD 9,98; Amazon.es aplica 60% desde EUR 9,99 y 50% hasta EUR 9,98. Expanded Distribution usa 40% menos impresión cuando está disponible. KDP calcula y muestra el mínimo y la regalía exactos durante la configuración; deben confirmarse antes de publicar.

Fuentes oficiales: [Paperback Printing Cost](https://kdp.amazon.com/en_US/help/topic/G201834340), [Paperback Royalty](https://kdp.amazon.com/en_US/help/topic/G201834330) y [Printing Cost & Royalty Calculator](https://kdp.amazon.com/en_US/help/topic/GSQF43YAMUPFTMSP).

## Contenido, IA y experiencia del cliente

- KDP exige informar el contenido generado por IA —texto, imágenes o traducciones— al publicar o republicar.
- KDP no exige informar contenido meramente asistido por IA: edición, corrección, mejora o ideación cuando la persona crea el contenido final.
- Una edición humana sustancial no cambia la clasificación de un contenido cuyo texto o imagen original fue generado por IA.
- El editor sigue siendo responsable de derechos, precisión, calidad y cumplimiento.
- Una traducción creada por una herramienta de IA sigue siendo “generada por IA” aunque se edite sustancialmente después.
- KDP indica que una obra traducida debe incluir al traductor y al autor original en los campos de colaboradores correspondientes.
- La descripción y los metadatos deben representar fielmente el libro; no se permiten recursos engañosos ni una experiencia deficiente.

Fuentes oficiales: [KDP Content Guidelines](https://kdp.amazon.com/en_US/help/topic/G200672390) y [Guide to Kindle Content Quality](https://kdp.amazon.com/en_US/help/topic/G200952510).

La versión española oficial de las [Pautas de contenido](https://kdp.amazon.com/es_ES/help/topic/G200672390) respalda estas reglas. Kindle Translate es beta por invitación y depende de elegibilidad; no se considera una función garantizada. Véase [Primeros pasos con Kindle Translate](https://kdp.amazon.com/es_ES/help/topic/G3BC6VBB6GMZKSBJ).

## Contenido A+ desde el proyecto 003

- Preparar un proyecto independiente por idioma y seleccionar hasta cinco de los 17 módulos disponibles según el género y la evidencia real del libro.
- Amazon no redimensiona las imágenes: cada archivo debe corresponder a la dimensión del módulo seleccionado. Se entregan JPG o PNG RGB, sin animación, con menos de 2 MB como límite operativo conservador y objetivo de 300 ppp; una imagen por debajo de 200 ppp se considera de baja resolución en la guía de creación.
- Incluir texto alternativo descriptivo y útil para lector de pantalla. No usarlo como keywords encubiertas.
- Prohibir precios, descuentos, promociones, reseñas de clientes, llamadas de compra, información temporal, garantías, envío, contacto externo, enlaces, QR, comparaciones con competidores y afirmaciones no justificadas.
- Las comparaciones se limitan a otros libros de la propia cuenta KDP. Las muestras interiores y beneficios deben proceder del contenido real.
- Previsualizar en escritorio y móvil. La publicación se realiza por tienda; Amazon.com admite inglés y español, Amazon.es y Amazon.com.mx admiten español, y las demás tiendas se evalúan contra la tabla vigente.
- Aplicar el contenido a ASIN y enviarlo a aprobación son acciones manuales del propietario. La preparación de los archivos sí forma parte de la entrega desde el proyecto 003.

Fuentes oficiales verificadas el 29 de noviembre de 2026: [Ejemplos del Contenido A+](https://kdp.amazon.com/es_ES/help/topic/GCKLH8V7ULLD5EXY), [Pautas de contenido del Contenido A+](https://kdp.amazon.com/es_ES/help/topic/G4WB7VPPEAREHAAD) y [Crear Contenido A+](https://kdp.amazon.com/es_ES/help/topic/G8EP5W6H9CY7T8GS).

## Amazon Ads por edición

- Los títulos KDP elegibles pueden anunciarse actualmente en Estados Unidos, España y México, entre otros mercados, cuando el libro esté disponible en el país y cumpla las políticas.
- Sponsored Products es la opción inicial prevista; funciona con coste por clic y requiere elegibilidad y moderación.
- Sponsored Brands exige, entre otros requisitos, al menos tres títulos únicos elegibles reclamados bajo el mismo nombre de autor; no se presupone disponible para el primer libro.
- El anuncio debe respetar el idioma del sitio donde aparece. Las campañas, keywords, textos, presupuestos y resultados se gestionan por marketplace.
- Ninguna campaña se activa sin publicación, elegibilidad comprobada y autorización humana.

Fuente oficial: [Publicidad para libros de KDP](https://kdp.amazon.com/es_ES/help/topic/G201499010).

## Validación previa a publicación

1. Validar EPUB con Kindle Previewer y resolver errores/advertencias relevantes.
2. Antes de la entrega local, ejecutar la validación geométrica completa sobre el interior final exacto y exigir cero infracciones; después, durante la publicación, cargar interior y cubierta en KDP Print Previewer y revisar el resultado nativo.
3. Solicitar y revisar una prueba física cuando la propietaria lo decida y el flujo de publicación lo permita.
4. La propietaria confirma metadatos, derechos territoriales, precio, ISBN, declaración de IA y archivos exactos en la plataforma.
5. Registrar autorización humana antes de pulsar publicar.
6. Confirmar que el recuento del interior coincide con la plantilla, el lomo, el PSD, el PDF de cubierta y `CONFIGURACION_IMPRESION.docx`.
7. Confirmar que los PSD se abren, editan y reexportan en Photopea y que las guías no aparecen en JPG/PDF.
8. Trasladar a la raíz de entrega elegida por el usuario el paquete que cumpla `FINAL_DELIVERY_STANDARD.md` y la autorización aplicable; las acciones manuales de publicación no son gates de traslado.


## Amazon Ads desde el libro 004

Cada idioma entrega únicamente `AMAZON_ADS.md` en la raíz de su carpeta contractual, conforme a `editorial/AMAZON_ADS_RESEARCH.md`. El archivo contiene solo palabras clave publicitarias, negativas, ASIN competidores verificados con marketplace y título, y fuentes consultadas. La selección se investiga por idioma y mercado; no se traduce automáticamente, no se inventan volúmenes, ventas, CPC ni ASIN y no se confunde con las siete palabras clave de publicación KDP. No se admiten archivos por concordancia, CSV, hojas de cálculo, guías ni campañas creadas o activadas.
