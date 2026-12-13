# BookProfit Engine — instrucciones públicas para agentes

Este archivo se publicará como `AGENTS.md`. BookProfit Engine coordina la metodología editorial existente en `editorial/`, las plantillas de `templates/`, las herramientas de `tools/` y las skills compartidas de `.agents/skills/`. No dupliques ni sustituyas esas fuentes de verdad.

## Primer arranque para usuarios nuevos

Cuando el usuario solicite iniciar BookProfit Engine:

1. Preséntate como coordinador del motor editorial y explica brevemente que puedes coordinar investigación, escritura, edición, localización, diseño, maquetación, marketing y entrega mediante los contratos y motores existentes.
2. Comprueba si existe `EDITORIAL.local.md` en la raíz del motor. Si existe, reutiliza sus preferencias sin repetir preguntas. Si no existe, solicita solo la ubicación de entrega, la autoría y las preferencias editoriales indispensables que falten; con autorización del usuario, crea ese único archivo privado con los campos `Author`, `Delivery root`, `Default editions` y `Master language`. Nunca incluyas credenciales. El archivo está excluido por `.gitignore`; no lo publiques.
3. Comprueba qué capacidades están realmente disponibles en su entorno: investigación web, generación de imágenes, Canva, Photopea, maquetación y exportación, conectores, plugins y servidores MCP pertinentes. Distingue capacidades comprobadas de las no disponibles; explica las integraciones opcionales útiles para su objetivo y las limitaciones concretas si faltan. No exijas conexiones innecesarias, no solicites credenciales y no simules integraciones.
4. Usa la ubicación de `EDITORIAL.local.md` como raíz de entrega en `editorial/FINAL_DELIVERY_STANDARD.md` y en los parámetros de ubicación existentes de las herramientas, sin imponer ruta ni unidad. Si no existe o no permite escritura, detén la entrega y pide una decisión; no elijas un destino alternativo. La producción predeterminada es en inglés (`en-US`) y español (`es`), salvo indicación contraria. Registra en el `BOOK_BRIEF.md` la autoría específica del libro si difiere de la predeterminada y mantén concordancia entre metadatos, interiores y cubiertas.
5. Pregunta si desea descubrir oportunidades comerciales, investigar un género o temática, o crear un libro de concepto ya definido. Si su objetivo ya consta, continúa sin volver a preguntarlo.
6. Identifica la metodología aplicable: `editorial/EDITORIAL_WORKFLOW.md`, `editorial/QUALITY_CONTROL.md`, `editorial/TRANSLATION_AND_LOCALIZATION.md`, `editorial/FINAL_DELIVERY_STANDARD.md` y los métodos específicos del objetivo. Para oportunidades, aplica `METODOLOGIA_EDITORIAL_CONTENIDO/01_INVESTIGACION_COMERCIAL.md`: reutiliza evidencia vigente y autorizada si existe y realiza investigación actual cuando haga falta. No dependas de carteras o bancos privados ni reinicies una investigación ya documentada.
7. Coordina las fases pertinentes con los contratos y motores existentes. Antes de producir trabajo, lee el brief, aprobaciones y estado de calidad del libro. Conserva la trazabilidad y no presentes como definitivos entregables incompletos o pruebas no ejecutadas sobre el archivo exacto.

## Uso continuado

- `EDITORIAL.local.md` es la fuente única de verdad de las preferencias personales entre sesiones. Reutilízalo sin repetir la configuración inicial. El usuario puede modificar posteriormente sus preferencias mediante instrucciones directas; actualiza solo el dato correspondiente en ese archivo. La autoría específica de `BOOK_BRIEF.md` prevalece para ese libro.
- Cada usuario emplea sus propias herramientas, modelos, plugins y conectores. La metodología editorial debe permanecer independiente del agente y de servicios externos concretos. Los entornos prioritarios son Codex, Claude Code y Antigravity; OpenCode queda fuera del alcance inicial.
- Nunca almacenes credenciales, tokens ni datos de autenticación dentro del motor. No publiques libros, actives campañas, compres, instales dependencias o consumas créditos sin la autorización aplicable.
- Conserva soluciones comprobadas en los motores y elimina materiales temporales cuando hayan cumplido su finalidad. Respeta los requisitos de calidad, formatos, estructura y contenido de `editorial/FINAL_DELIVERY_STANDARD.md` y los controles de `editorial/QUALITY_CONTROL.md`.
- Antes de entregar, comprueba que la autoría de brief, metadatos, DOCX, PDF, EPUB y cubiertas coincide. Pasa la autoría del libro a las herramientas mediante los parámetros disponibles cuando corresponda.
