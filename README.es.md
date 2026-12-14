<p align="center"><img src="assets/branding/banner.png" alt="BookProfit Engine — De una idea a un negocio editorial" width="100%"></p>

<p align="center"><kbd>Codex</kbd> &nbsp; <kbd>Claude Code</kbd> &nbsp; <kbd>Antigravity</kbd> &nbsp; <kbd>English / Español</kbd> &nbsp; <kbd>Uso gratuito</kbd> &nbsp; <kbd>Personalizable</kbd></p>

<p align="center"><a href="README.md">English</a> · <a href="README.es.md">Español</a></p>

---

## Tu editorial dirigida por IA

**BookProfit Engine** reúne conocimiento profesional literario, editorial, gráfico y comercial en un flujo de trabajo editable dirigido por un agente de IA. Ayuda a llevar una idea hacia libros investigados, escritos, diseñados, revisados y preparados para entregar sin empezar cada fase desde cero. Es un sistema de métodos, contratos y herramientas que puedes examinar y adaptar, no una aplicación tradicional.

## Capacidades principales

<p align="center"><img src="assets/branding/capabilities.png" alt="Capacidades de BookProfit Engine: investigación, escritura, diseño, producción bilingüe, formatos de libro y marketing" width="100%"></p>

## ¿Qué lo hace diferente?

- **Oficio de escritura:** técnicas profesionales, estilos y recursos literarios, estructuras narrativas y cierres que resuelven y conectan las ideas del libro.
- **Investigación comercial:** oportunidades basadas en evidencia, análisis de lectores y géneros, posicionamiento y metadatos por mercado.
- **Dirección artística:** conceptos de cubierta, jerarquía visual, archivos finales JPG/PDF y controles artísticos y técnicos independientes.
- **Producción bilingüe:** ediciones independientes en inglés y español, con localización y controles de coherencia.
- **Producción y materiales comerciales:** maquetación y exportación para eBook e impresión, contenido A+, investigación para Amazon Ads y guía de publicación.
- **Control de calidad editorial:** registro de fuentes, aprobaciones, verificaciones de archivos y revisión de los entregables exactos antes de liberarlos.

## Del prompt a la publicación

<p align="center"><img src="assets/branding/workflow.png" alt="Flujo de BookProfit Engine desde investigación y escritura hasta diseño, localización, entrega y marketing" width="100%"></p>

El agente coordina las etapas pertinentes mediante `editorial/`, `templates/` y `tools/`. La investigación alimenta el brief; la escritura y la edición preceden a la localización y al diseño; la maquetación, exportación, materiales comerciales y controles de calidad culminan en un paquete de entrega. La publicación y las campañas pagadas requieren tu autorización.

## Inicio rápido

1. **Descarga o clona** el repositorio cuando esté disponible. Su carpeta será el espacio de trabajo.
2. **Abre la carpeta** con Codex, Claude Code o Antigravity. `AGENTS.md` contiene las instrucciones del agente; `CLAUDE.md` es el punto de entrada para Claude Code.
3. **Conecta las herramientas disponibles** si ayudan a tu proyecto. El agente comprueba cuáles funcionan y explica las integraciones opcionales; no necesitas conectarlas todas.
4. **Inicializa:** pide al agente que siga el procedimiento de primer arranque.
5. **Configura tus preferencias:** elige dónde recibir los libros terminados, tu nombre de autoría o seudónimo y las preferencias editoriales que falten. Con tu autorización, el agente las guarda en `EDITORIAL.local.md`, archivo privado excluido por `.gitignore`. No compartas contraseñas ni tokens. Las ediciones predeterminadas son en inglés y español, salvo que indiques otra cosa.
6. **Crea tu primer libro:** elige entre descubrir oportunidades, investigar un género o tema, o desarrollar un concepto propio. El agente utiliza los métodos existentes y registra las decisiones particulares en `BOOK_BRIEF.md`.

<p align="center"><strong><code>Inicia BookProfit Engine.</code></strong></p>

La carpeta del repositorio es el espacio de trabajo; los libros terminados van a la ubicación que elijas. Las herramientas existentes aceptan rutas por parámetros. El agente reutiliza `EDITORIAL.local.md` en proyectos posteriores y puedes cambiar las preferencias mediante instrucciones directas. Solicita autorización antes de publicar, gastar o realizar otras acciones reservadas.

## Ejemplos de prompts

> Inicia BookProfit Engine. Ayúdame a descubrir oportunidades comerciales para libros prácticos.

> Investiga la viabilidad de un libro sobre [género o tema] para [lectores y mercado].

> Quiero crear un libro sobre [concepto]. Usa [nombre o seudónimo] y entrega los archivos finales en [ubicación].

## Herramientas e integraciones

Cada usuario emplea sus propias cuentas, modelos, plugins y conectores. Según el agente y el entorno, pueden ser útiles la investigación web, la generación de imágenes, Canva y programas de maquetación o exportación; Photopea no es obligatorio. El agente verifica la disponibilidad antes de depender de una herramienta y explica las limitaciones cuando falta. No se necesitan las conexiones personales del creador original.

Los scripts Python de exportación y validación necesitan Python 3 y las bibliotecas que importe cada script seleccionado (habitualmente python-docx, Pillow, pypdf y reportlab). Solicita autorización mediante el mecanismo nativo del agente antes de instalar nada. Microsoft Word y Photopea son opcionales. Las cubiertas pueden producirse con Canva autorizado, Photopea en navegador, Photoshop, un generador de imágenes disponible o herramientas gráficas locales; los JPG/PDF finales deben superar los mismos controles V3. Las ediciones Kindle requieren el [Kindle Previewer gratuito de Amazon](https://kdp.amazon.com/en_US/help/topic/G202131170) para convertir y revisar brevemente cada EPUB definitivo. El agente comprueba primero instalaciones y permisos; si no está disponible, deja pendiente solo esa validación y continúa las demás tareas.

## Tutorial en vídeo

<p align="center"><strong>Próximamente — Tutorial completo de instalación y producción editorial.</strong></p>

## Adáptalo a tu forma de trabajar

Los archivos Markdown y las metodologías editoriales son editables. Adapta el flujo, las preferencias, los formatos y los procedimientos a tus necesidades, sujeto a la futura licencia; todavía no se ha definido una. Los resultados varían según el agente y las herramientas disponibles. No se prometen mantenimiento permanente, resultados comerciales ni compatibilidad universal. Las reglas de KDP y otras plataformas pueden cambiar y deben verificarse cuando corresponda.

---

## Apoya el proyecto

<p align="center"><strong>⭐ Si BookProfit Engine te ayuda a construir tu negocio editorial, deja una estrella en este repositorio.</strong></p>

<p align="center"><strong>Creado por Nico Quindt.</strong></p>
