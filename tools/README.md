# Herramientas editoriales

Las herramientas apoyan el contrato vigente de editorial/FINAL_DELIVERY_STANDARD.md. No se publican libros, activan campañas, almacenan credenciales ni consumen créditos sin autorización.

- editorial_quality/analyze_manuscript.py: señales configurables; no aprueba por sí solo un manuscrito.
- editorial_export/build_final_artifacts.py: CLI de EPUB y PDF derivados del maestro Markdown. La función histórica de DOCX puede permanecer para reproducir libros antiguos, pero la CLI no genera manuscritos Word.
- editorial_export/build_delivery_candidate.py: ensambla por formato la guía DOCX bilingüe, EPUB/JPG Kindle, PDF interior/cubierta, AMAZON_ADS.md y A+ cuando corresponden. Su JSON de entrada declara autoría, guía, ediciones, archivos y dimensiones de impresión; --check-config comprueba entradas sin escribir.
- editorial_export/validate_delivery_candidate.py: verifica integridad, manifiesto interno, formatos, dimensiones y geometría del PDF final. No exige PSD, plantilla PNG, manuscrito DOCX ni configuración DOCX separada.
- editorial_export/photopea_bridge.py y validate_photopea_psd.py: herramientas históricas opcionales para reproducciones anteriores; no son gates del contrato vigente ni requieren instalación.
- editorial_export/build_cover_assets.py: productor histórico del libro 001; sus parámetros de plantilla son opcionales y no definen el contrato actual.

El manifiesto técnico del candidato permanece internamente y no se entrega al propietario. El validador comprueba estructura y correspondencia básica de GUIA_DE_PUBLICACION.docx sin requerir Microsoft Word; su resultado no certifica la presentación visual. Comprueba estructura EPUB y geometría PDF, pero no ejecuta Kindle Previewer. La conversión y muestra visual de cada EPUB exacto se registran por separado. Los gates artístico-comercial y KDP siguen siendo obligatorios sobre archivos finales exactos.
