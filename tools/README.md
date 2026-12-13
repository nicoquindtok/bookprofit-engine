# Herramientas editoriales

Este directorio se reserva para auxiliares reproducibles de validación, conversión y control de versiones.

Reglas permanentes:

- no se instalan dependencias;
- no se desarrollan scripts de exportación sin su fase y autorización;
- la producción y validación de PSD requieren prueba real del archivo exacto en Photopea;
- no se automatiza publicación;
- no se almacenan credenciales ni tokens;
- no se llama a generación de Canva con créditos.

Toda herramienta documenta entradas, salidas, versión, licencia, límites, pruebas, reversibilidad y relación con los archivos canónicos.

## Herramientas implementadas

- `editorial_quality/analyze_manuscript.py`: analizador determinista multilingüe y configurable de señales editoriales. No instala dependencias, no usa red, no detecta autoría por IA y no emite por sí solo una aprobación. Véase `editorial_quality/README.md`.

La investigación técnica posterior podrá evaluar Photopea, herramientas locales, scripts y alternativas gratuitas o de bajo coste para producir PSD por capas. No se declarará una solución compatible hasta probar un archivo real con capas y texto editables y reexportación correcta; un servicio de pago requerirá aprobación previa.


### Ensamblado, validación y puente Photopea configurables

`editorial_export/build_delivery_candidate.py` recibe `--book-root`, `--config`, `--stage` y `--languages`; el JSON suministrado por el libro debe declarar autoría, guía DOCX, ediciones, parámetros de impresión, rutas de artefactos e informes exactos. `--check-config` verifica las entradas sin escribir. El script no aporta títulos, dimensiones ni declaraciones de calidad por defecto.

`editorial_export/validate_delivery_candidate.py` recibe `--stage` o `--book-root`, `--languages` y, cuando se disponga de ellos, `--expectations`; coteja hashes del manifiesto, estructura de EPUB/DOCX, dimensiones, PDF y geometría del interior exacto. Una plantilla KDP de 600 ppp y un PSD de cubierta de 300 ppp pueden representar la misma geometría física: la comparación admite una escala entera coherente en ambos ejes, con tolerancia de redondeo, en vez de exigir píxeles idénticos. Un manifiesto divergente sigue siendo fallo.

`editorial_export/photopea_bridge.py` recibe `--book-root`, `--config`, `--output-root` y `--languages`. El JSON del libro proporciona los scripts de portada y cubierta y sus destinos; el puente conserva creación, edición de prueba, inspección y render. `--check-config` enumera trabajos sin iniciar el servidor. Su disponibilidad no demuestra que un PSD concreto haya superado la prueba real en Photopea.

