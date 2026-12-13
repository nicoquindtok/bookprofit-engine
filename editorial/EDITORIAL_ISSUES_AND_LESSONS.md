# Editorial issues and lessons register

This is the persistent cross-project register for validated quality incidents and reusable controls. It does not replace book-specific reports. A lesson becomes a control only after evidence and scope have been reviewed.

## Fields

| Field | Meaning |
|---|---|
| ID/date | Stable identifier and discovery date |
| Project/version | Exact affected artifact and hash when available |
| Detection | Executable, AI semantic, external editorial or human |
| Symptom/evidence | Located, reproducible observation |
| Root cause | Why the workflow allowed it |
| Reader/business impact | Consequence if uncorrected |
| Correction | Local action taken |
| Preventive control | Reusable check added |
| Scope | universal, language, genre, audience or exception |
| Status/owner | open, mitigated, resolved or retired |

## Incidents

### EQL-001 — Narrow checks were treated as proof of naturalness

- **Date:** 2026-11-29
- **Project/version:** Book 001 en-US `1.0.0-rc1`, SHA-256 `e109259600d2756c1c6385d01a42b8db5d7965b0b7b5feff4cab43023febc2f8`.
- **Detection:** external editorial assessment followed by independent AI semantic review and deterministic measurement.
- **Symptom/evidence:** the prior review passed repetition and naturalness from zero exact duplicate paragraphs, a five-word phrase scan, mean sentence length and grammatical fluency. It did not test chapter concentration, recurring constructions, lexical similarity, administrative diction, reader connection or narrative movement. Independent review scored naturalness 7.4, reader connection 7.7 and narrative variety 7.2.
- **Root cause:** the old checklist mixed presence/grammar checks with semantic conclusions and had no explicit threshold profile, evidence rubric, independent evaluation context or correction loop.
- **Impact:** a grammatically clean and useful manuscript could still tire its low-capacity audience, weaken its commercial promise and advance prematurely to translation.
- **Correction:** preserve rc1; run deterministic baseline; perform an independent semantic review; apply localized prose corrections; rerun affected and full checks.
- **Preventive control:** analyzer v1, structured nine-dimension rubric, separation of drafting/evaluation/correction/post-validation, maximum three correction cycles, and a hard gate before translation or graphics.
- **Scope:** universal process lesson; term thresholds and voice corrections are language-, genre- and audience-specific.
- **Status/owner:** control failure resolved 2026-11-29; Book 001 rc2 passed postvalidation with non-blocking observations. Human manuscript acceptance remains separate. Owner: editorial quality responsibility.

### EQL-002 — Reader connection and sample value were implicit rather than traceable

- **Date:** 2026-11-29
- **Project/version:** Book 001 en-US `1.0.0-rc2`, SHA-256 `cef9d07cbeb5b7a1620c8adb618b196cf7549c0b8645e0946f3ab9da08058a3e`.
- **Detection:** permanent system-extension request followed by opening, promise and KDP-sample audit.
- **Symptom/evidence:** rc2 delivered early value and fulfilled its commercial promise, but recognition began with instruction rather than a concrete reader situation; two minimum exercise routes appeared after fuller forms; promises and sample usefulness had no canonical reconciliation artifact.
- **Root cause:** the nine-dimension rubric covered connection and commercial value at a high level but did not require an evidence classification, narrative approach, promise register or estimated/actual sample distinction.
- **Impact:** a future manuscript could score well overall while delaying differentiation, adding avoidable cognitive load, leaving an anticipation unresolved or wasting the sales sample.
- **Correction:** integrate `READER_CONNECTION_METHOD.md`; create Book 001's promise register; make six localized prose/order corrections; estimate sample range with explicit limits; rerun deterministic and independent semantic controls.
- **Preventive control:** reader profile and narrative approach before drafting; incremental promise/loop/load checks; full closing reconciliation; actual formatted-preview check; no new weighted dimension or self-score without evidence.
- **Scope:** universal process controls; technique choice and sample interpretation remain genre-, format-, language- and marketplace-specific.
- **Status/owner:** system control implemented; Book 001 rc3 independently passed at 8.81/10 with two minor observations and was accepted by APR-011. Final artifact/publication approval remains separate. Owner: editorial quality responsibility.

### EQL-003 — Tool exposure and visual quantity can be mistaken for production value

- **Date:** 2026-11-29
- **Project/version:** Book 001 visual planning against en-US `1.0.0-rc3`; Canva capability snapshot dated 2026-11-29.
- **Detection:** real Canva read-only inspection plus review of the twenty planned visual candidates.
- **Symptom/evidence:** Canva exposes 37 tools, but only six read operations were proven; no MCP export to EPUB, DOCX, PDF or layered PSD was present. The original plan labeled fourteen of twenty candidates essential although several were already better represented as semantic tables, lists or sections.
- **Root cause:** capability inventory and early ideation did not yet require proof of the exact production route or a per-resource utility decision against a text-first alternative.
- **Impact:** a future project could spend credits, add inaccessible image text, duplicate content, create maintenance burden or claim editability/export not actually demonstrated.
- **Correction:** distinguish exposed from executed tools; reduce Book 001 to ten selected resources, six text-first items and four conditional items; choose VIS-06 as the representative test only after gates.
- **Preventive control:** require explicit function, canonical text source, simplest viable medium, language/format/accessibility fields, real render inspection and recorded Canva operations. Simple diagrams may not use image generation by default.
- **Scope:** universal workflow lesson; the selected resource count and visual form are project-specific.
- **Status/owner:** control implemented; production and real output tests remain blocked pending human gates. Owner: visual direction and editorial quality responsibilities.

### EQL-004 — Structural PDF preflight did not prove printable geometry

- **Date:** 2026-11-30
- **Project/version:** Book 001 print interiors rc1, en-US SHA-256 `fc0da5afaf68e1687b2db8f6c9d03f95f13070e70e0182096dca5142b62214c4`, es SHA-256 `5a02438d06ff58b3ae0e716a2b0e0658b82f7fb7a8097a47b449d50b84135175`.
- **Detection:** Amazon KDP Print Previewer rejection reported by the owner, followed by exact-file coordinate analysis.
- **Symptom/evidence:** the footer used centered page numbers on an anchor close to the outer edge. Two-digit numbers exceeded the strict official boundary by about `0.117 pt`; three-digit numbers extended about `2.407 pt` beyond it, matching the reported onset at page 100. The prior local PASS checked size, fonts, encryption and visual output but not real object coordinates.
- **Root cause:** pagination geometry was not part of the deterministic delivery gate, and centering allowed added digits to grow both inward and outward.
- **Impact:** a locally accepted package was rejected at publication, blocking upload and invalidating the prior delivery PASS for the print interiors.
- **Correction:** preserve rc1; anchor even numbers left and odd numbers right at `0.375 in`; move the baseline to `0.40 in`; number every physical page after page 1; regenerate only the two print interiors and dependent configuration/manifest/QA files.
- **Preventive control:** scan 100% of every exact final print PDF, record SHA-256 and object coordinates, distinguish bleed and nonprinting objects, require zero infringements, and run digit-transition regressions including synthetic 999/1000 without producing a thousand-page book.
- **Scope:** universal print-production control. Existing projects are reviewed against official minimums; the strengthened outside-aligned numbering standard applies to future production and any corrected artifact.
- **Status/owner:** resolved for Book 001 rc2 with 232/232 pages scanned and zero violations. KDP approval remains pending owner execution on the corrected files. Owner: layout and editorial quality responsibilities.

## Adoption rule

Universal lessons update the shared workflow. Language, genre and audience lessons update a versioned profile or book style sheet. Exceptions stay in the book report and must not silently become general rules. Metric optimization without reader benefit is prohibited.
