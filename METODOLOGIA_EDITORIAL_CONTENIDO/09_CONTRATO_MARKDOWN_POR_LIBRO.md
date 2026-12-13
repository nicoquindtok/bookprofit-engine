# Contrato Markdown por libro

## Convención de raíz

Cada proyecto de contenido usa:

```text
NNN-slug-del-libro/
```

- `NNN`: identificador numérico de tres dígitos, por ejemplo `002`.
- `slug-del-libro`: nombre breve en minúsculas ASCII, palabras separadas por guiones.
- El slug es identificador de trabajo; un cambio de título comercial no obliga a renombrarlo.

Este contrato se limita a investigación, planificación, manuscritos, traducción, metadatos, marketing textual y evaluación editorial preliminar. Excluye carpetas globales, activos gráficos, diseño, maquetación, exportaciones, paquetes finales, aprobaciones humanas y certificaciones técnicas.

## Árbol exacto de la plantilla

```text
002-[slug-del-libro]/
├── BOOK_BRIEF.md
├── research/
│   ├── MARKET_RESEARCH.md
│   ├── COMPETITOR_ANALYSIS.md
│   ├── CUSTOMER_PAIN_POINTS.md
│   ├── KEYWORD_RESEARCH.md
│   ├── TARGET_AUDIENCE.md
│   ├── COMMERCIAL_OPPORTUNITY.md
│   ├── SOURCE_REGISTER.md
│   └── PRODUCTION_SOURCE_CHECK.md
├── planning/
│   ├── TITLE_PROPOSALS.md
│   ├── EDITORIAL_POSITIONING.md
│   ├── BOOK_OUTLINE.md
│   ├── CHAPTER_PLAN.md
│   ├── NARRATIVE_STYLE.md
│   ├── BOOK_METHOD.md
│   ├── PROMISE_REGISTER.md
│   └── THIRTY_DAY_PROGRAM.md
├── manuscript/
│   ├── README.md
│   ├── en-US/
│   │   ├── README.md
│   │   ├── MANUSCRIPT.md
│   │   └── CHECKPOINT.md
│   └── es/
│       ├── README.md
│       ├── MANUSCRIPT.md
│       ├── TRANSLATION_NOTES.md
│       └── CHECKPOINT.md
├── metadata/
│   ├── README.md
│   ├── en-US/README.md
│   └── es/README.md
├── marketing/
│   ├── README.md
│   ├── en-US/README.md
│   └── es/README.md
└── quality/
    ├── en-US/
    │   ├── README.md
    │   └── EDITORIAL_REVIEW.md
    └── es/
        ├── README.md
        └── LOCALIZATION_REVIEW.md
```

## Obligatoriedad y contenido

| Ruta | Estado | Idioma | Contenido esperado |
|---|---|---|---|
| `BOOK_BRIEF.md` | obligatorio | de trabajo; campos en-US/es | Fuente de verdad compartida, variantes, propuesta, lector, límites, hipótesis comercial y localización. |
| `research/MARKET_RESEARCH.md` | obligatorio | idioma de trabajo; secciones por mercado | Método, alcance, hechos, inferencias, límites, lectura de mercado y conclusión bilingüe. |
| `research/COMPETITOR_ANALYSIS.md` | obligatorio | idioma de trabajo | Comparables directos/adyacentes por mercado, metadatos verificables, fortalezas, debilidades y huecos. |
| `research/CUSTOMER_PAIN_POINTS.md` | obligatorio | idioma de trabajo; lenguaje original preservado cuando proceda | Método cualitativo, problemas funcionales/emocionales, objeciones, lenguaje y cautelas. |
| `research/KEYWORD_RESEARCH.md` | obligatorio | secciones en-US/es | Frases, intención, relevancia, saturación visible, ambigüedades, candidatas y límites. |
| `research/TARGET_AUDIENCE.md` | obligatorio | idioma de trabajo | Público primario/secundario, perfiles de uso, inclusiones, exclusiones, desconocidos y diferencias por mercado. |
| `research/COMMERCIAL_OPPORTUNITY.md` | obligatorio | idioma de trabajo | Dictamen, hechos/hipótesis, producto, precio/categorías provisionales, riesgos, umbrales y recomendación. |
| `research/SOURCE_REGISTER.md` | obligatorio | datos en idioma de fuente | Registro SRC trazable; ninguna fuente no abierta se marca verificada. |
| `research/PRODUCTION_SOURCE_CHECK.md` | obligatorio antes de redactar | idioma de trabajo | Control acotado de originalidad/metodología y fuentes sensibles necesarias para producir. |
| `planning/TITLE_PROPOSALS.md` | obligatorio | secciones en-US/es | Opciones, búsquedas, matriz ponderada, riesgos, descartes y recomendación. |
| `planning/EDITORIAL_POSITIONING.md` | obligatorio | idioma de trabajo; variantes por edición | Posicionamiento, promesa, territorio, pilares, límites, mensajes y criterios. |
| `planning/BOOK_OUTLINE.md` | obligatorio | títulos en-US/es | Arquitectura anotada, responsabilidades, progresión, extensión y comprobación de redundancia. |
| `planning/CHAPTER_PLAN.md` | obligatorio | títulos en-US/es | Objetivo, problema, contenido, subsecciones, ejemplos, ejercicio, resultado, extensión y fuentes por unidad. |
| `planning/NARRATIVE_STYLE.md` | obligatorio | maestro en-US; reglas es | Voz de Nicole Queen, relación con lector, patrones a evitar, ejemplos, ejercicios y localización. |
| `planning/BOOK_METHOD.md` | condicional | en-US con adaptación es | Método propio solo si el concepto lo requiere; nombre, elementos, decisiones, aplicaciones, límites y originalidad. |
| `planning/PROMISE_REGISTER.md` | obligatorio | maestro en-US; equivalencias es cuando cambien | Perfil, promesas, origen, resolución localizada, bucles y regla de cambio. |
| `planning/THIRTY_DAY_PROGRAM.md` | condicional | en-US/es | Solo si el concepto aprobado contiene un programa de treinta jornadas; no se impone a otros géneros. |
| `manuscript/README.md` | obligatorio | breve | Regla de fuente maestra y derivación lingüística. |
| `manuscript/en-US/README.md` | obligatorio | en-US | Estado y función del maestro. |
| `manuscript/en-US/MANUSCRIPT.md` | obligatorio | en-US | Texto completo canónico. |
| `manuscript/en-US/CHECKPOINT.md` | obligatorio durante producción | en-US | Versión, última unidad, siguiente unidad, recuento, verificación y flags. |
| `manuscript/es/README.md` | obligatorio | es | Fuente exacta y estado de la edición derivada. |
| `manuscript/es/MANUSCRIPT.md` | obligatorio | es | Texto completo localizado. |
| `manuscript/es/TRANSLATION_NOTES.md` | obligatorio | es, con términos en-US | Fuente/hash, proceso, IA, glosario, decisiones, controles y cambios. |
| `manuscript/es/CHECKPOINT.md` | obligatorio durante producción | es | Fuente congelada, versión, estado, última unidad, siguiente unidad y QA. |
| `metadata/README.md` | obligatorio | breve | Regla de separación por edición. |
| `metadata/en-US/README.md` | obligatorio | en-US | Registro textual de título, subtítulo, descripción, siete keywords, categorías, precio, marketplaces, público, propuesta, argumentos e IA. |
| `metadata/es/README.md` | obligatorio | es | Los mismos campos, investigados de forma independiente. |
| `marketing/README.md` | obligatorio | breve | Límites y coherencia con brief/manuscrito. |
| `marketing/en-US/README.md` | obligatorio | en-US | Descripción promocional, A+ textual, mensajes, anuncios propuestos y restricciones. |
| `marketing/es/README.md` | obligatorio | es | Contenido equivalente localizado e investigado por marketplace. |
| `quality/en-US/README.md` | obligatorio | en-US | Estado de controles editoriales preliminares y limitaciones. |
| `quality/en-US/EDITORIAL_REVIEW.md` | obligatorio | en-US | Rúbrica, evidencia, hallazgos, extensión, promesas, veredicto preliminar y pendientes. |
| `quality/es/README.md` | obligatorio | es | Estado de controles de localización/editoriales y limitaciones. |
| `quality/es/LOCALIZATION_REVIEW.md` | obligatorio | es | Paridad, fidelidad, naturalidad, terminología, seguridad, hallazgos y veredicto preliminar. |

## Relaciones canónicas

```text
SOURCE_REGISTER → investigación y afirmaciones
investigación → COMMERCIAL_OPPORTUNITY y TARGET_AUDIENCE
oportunidad + público → EDITORIAL_POSITIONING y TITLE_PROPOSALS
posicionamiento → BOOK_OUTLINE → CHAPTER_PLAN
método + voz + plan + fuentes → MANUSCRIPT en-US
brief + promesas + plan + manuscrito → EDITORIAL_REVIEW
en-US aprobado + TRANSLATION_NOTES → MANUSCRIPT es
en-US + es → LOCALIZATION_REVIEW
manuscritos aprobados + investigación por mercado → metadata y marketing
```

## Decisiones de fidelidad al sistema real

- Los nombres de archivo proceden de la estructura real observada.
- No existe actualmente un nombre canónico separado como `METADATA.md` o `MARKETING_COPY.md`; por eso los registros de cada idioma se mantienen en `README.md`.
- `BOOK_METHOD.md` y `THIRTY_DAY_PROGRAM.md` existen en el sistema real, pero se marcan condicionales para no obligar a todos los géneros a adoptar una metodología nombrada o un programa de treinta días.
- Se excluyen `APPROVAL_LOG.md`, informes de validación final y certificaciones técnicas porque solo puede emitirlos la editorial principal o la autoridad humana correspondiente.
- Se excluyen métricas operativas del piloto porque no son contenido editorial obligatorio de cada libro.

## Formato

- Markdown UTF-8.
- Rutas exclusivamente relativas.
- Encabezado H1 único por archivo.
- Fechas ISO `YYYY-MM-DD` cuando correspondan.
- IDs estables para fuentes y promesas.
- Versiones explícitas en manuscritos/checkpoints.
- Enlaces directos a fuentes, sin credenciales ni tokens.
- Marcadores de verificación permitidos durante borrador, prohibidos al cierre.
