---
name: amazon-ads-research
description: Investiga y valida palabras clave, negativos y ASIN competidores para el único AMAZON_ADS.md por idioma de libros editoriales terminados; no crea campañas ni sustituye las siete keywords KDP.
---

# Amazon Ads Research

Usa esta skill para preparar o auditar el entregable de investigación de Sponsored Products de una edición. No la uses para crear campañas, elegir pujas/presupuestos, producir tutoriales ni rellenar los siete campos de keywords de publicación KDP.

## Fuente canónica

Antes de actuar, lee completa [la metodología permanente](../../../editorial/AMAZON_ADS_RESEARCH.md). Ese documento gobierna fuentes, selección, ASIN, límites, estructura, QA y vigencia. No copies ni amplíes sus reglas dentro de otros archivos.

## Aplicación

1. Lee el brief, manuscrito/ficha final, mercado y las investigaciones comerciales existentes de la edición.
2. Reutiliza evidencia vigente y realiza solo las consultas públicas complementarias necesarias, por idioma y marketplace. No traduzcas listas entre ediciones.
3. Evalúa semánticamente intención, relevancia, compatibilidad y riesgos contra el libro real. No inventes métricas o identificadores.
4. Verifica cada ASIN y título en el marketplace declarado. Si no hay verificación fiable, omítelo.
5. Desde el libro 004, crea únicamente `<edición terminada>/<idioma>/AMAZON_ADS.md`; para 001–003 actúa solo ante petición posterior expresa.
6. Mantén exactamente las cuatro secciones y el formato definidos por la metodología. No generes CSV, Excel, guías ni archivos publicitarios auxiliares.
7. Ejecuta `tools/editorial_quality/validate_amazon_ads.py` sobre el archivo exacto y realiza después la revisión semántica y factual que el validador no puede sustituir.

La entrega de investigación no autoriza publicación, gasto ni activación de Amazon Ads.

