# Deterministic editorial quality analyzer

`analyze_manuscript.py` produces reproducible **signals** from Markdown manuscripts. It uses only the Python standard library and does not call a model, network service, AI detector or external API.

## Run

Derive a profile for the book and edition from `tools/editorial_quality/config/generic-es-practical-nonfiction.json`, then run with the actual project paths:

```powershell
python tools/editorial_quality/analyze_manuscript.py `
  --input "<manuscript.md>" `
  --config "<book-and-edition-profile.json>" `
  --output-json "<quality-signals.json>" `
  --output-report "<quality-signals.md>"
```

The JSON is the machine-readable evidence. The Markdown file is a compact reading aid. Both identify the source and profile hashes and include a reproducibility hash. Running the same analyzer version against the same paths and bytes produces the same structured result.

## Signals measured

- configured terms and expressions per 1,000 eligible words, globally and by chapter;
- exact duplicate paragraphs, repeated 4–6-grams and similar narrative paragraphs;
- repeated paragraph starts and configured grammatical constructions;
- sentence and paragraph length distributions;
- type/token, moving-window type/token and hapax ratios;
- approximate Flesch or Fernández-Huerta readability indicators;
- words by chapter and by classified content type;
- configured terminology variants;
- configured reader-question, promise and teaser-formula signals, which require semantic classification;
- required headings, forbidden production markers and basic link/URL consistency.

Regions are classified through explicit heading patterns. The existing analyzer can measure narrative, exercises and configured program sections independently from contents, references, glossaries, indexes and tables. For each book and edition, adapt the profile to its language, genre, audience, length, structure, content types, terminology and pending markers; set repetition and similarity thresholds for its actual form. The generic profile contains example thresholds, not universal standards. Book 001 profiles remain specific to that project and must not be reused for other books.

## Interpretation boundary

The tool does not determine quality, plagiarism, originality, truth, safety, reader emotion, commercial viability or whether text was written by a person or AI. A threshold breach is a review signal; staying below one is not approval. Similarity is lexical Jaccard similarity, not semantic equivalence. Readability uses heuristic syllable counts. Semantic review and human acceptance remain separate gates.

## Tests

```powershell
python -m unittest discover -s tools/editorial_quality/tests -v
```

The controlled suite covers exact repetition, term saturation, incomplete structure, empty and short files, English and Spanish profiles, legitimate repeated phrases, genre-specific thresholds, reference/glossary exclusion, controlled errors and deterministic reruns.

## Version and dependencies

- Analyzer version: `1.0.1`
- Result schema: `editorial-quality-signals/1.0`
- Runtime: Python 3, standard library only
- Network: none
- Mutations: only the explicitly requested output files


## Validador de AMAZON_ADS.md

Desde el libro 004, ejecutar sobre cada archivo contractual final:

```powershell
python tools/editorial_quality/validate_amazon_ads.py "<raíz de entrega>/<libro>/<idioma>/AMAZON_ADS.md"
```

El validador comprueba nombre, cuatro secciones exactas y ordenadas, líneas simples, duplicados, conflictos entre positivas y negativas, sintaxis de marketplace/ASIN/título y presencia de fuentes. No verifica la existencia real del ASIN, la relevancia comercial ni la autenticidad de las fuentes: esas comprobaciones siguen siendo semánticas y manuales conforme a `editorial/AMAZON_ADS_RESEARCH.md` y `editorial/QUALITY_CONTROL.md`.
