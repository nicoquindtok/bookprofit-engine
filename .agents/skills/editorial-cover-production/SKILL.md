---
name: editorial-cover-production
description: Responsable de composición gráfica y ejecución en Photopea u otras herramientas autorizadas (capas nativas independientes, medición aislada de píxeles renderizados, contraportada y exportación KDP) conforme a editorial/COVER_ART_DIRECTION.md.
---

# Editorial Cover Production (Producción Gráfica)

Usa esta skill para ejecutar el brief de `commercial-cover-design` y producir propuestas preliminares o archivos definitivos en `en-US` y `es`.

## Fuente canónica

Aplica íntegramente [editorial/COVER_ART_DIRECTION.md](../../../editorial/COVER_ART_DIRECTION.md) (§3–§12), `editorial/FINAL_DELIVERY_STANDARD.md` y la plantilla oficial KDP vigente de cada edición.

## Procedimiento obligatorio

1. **Área útil y plantilla (`§3, §12`):** calcula el área útil descontando los límites KDP más `0,125 in` de margen editorial adicional (`0,25 in` totales respecto al corte).
2. **Construcción en Photopea (`§11`):** crea capas independientes (imagen artística, fondo, capas tipográficas nativas editables con capa independiente por palabra cuando cambie el tamaño, elementos gráficos y guías ocultables `safe_guides_hideable` / `kdp_guides_hideable`).
3. **Medición real de caracteres renderizados (`§3–§5, §13`):** renderiza prueba preliminar, mide por renderizado aislado de capas el ancho y altura visibles reales (título `70–90 %` ancho y `35–55 %` alto; subtítulo `70–90 %` ancho, `>= 16 pt` impreso o `>= 45 px` mayúsculas en `1600×2560`), verifica contraste `>= 4,5:1` y ajusta saltos/escalas por idioma hasta cumplir.
4. **Contraportada y autoría (`§10`):** usa la descripción aprobada (`encabezado >= 22 pt`, `cuerpo 13–15 pt` / mín. `12 pt`, interlineado `120–140 %`, ancho `75–90 %`, código de barras libre) e integra la autoría registrada en `BOOK_BRIEF.md` o, en su ausencia, en `EDITORIAL.local.md`, sin recuadros ni bandas.
5. **Exportación y miniaturas (`§9`):** genera `100`, `150` y `250 px` a tamaño real (sin EPUB/PDF/PSD definitivos antes de aprobar preliminares, y sin Kindle en libros solo impresos) y entrega a `editorial-cover-review`.
