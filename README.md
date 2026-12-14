<p align="center"><img src="assets/branding/banner.png" alt="BookProfit Engine — From an idea to a publishing business" width="100%"></p>

<p align="center"><kbd>Codex</kbd> &nbsp; <kbd>Claude Code</kbd> &nbsp; <kbd>Antigravity</kbd> &nbsp; <kbd>English / Español</kbd> &nbsp; <kbd>Free to use</kbd> &nbsp; <kbd>Customizable</kbd></p>

<p align="center"><a href="README.md">English</a> · <a href="README.es.md">Español</a></p>

---

## Your AI publishing house

**BookProfit Engine** brings literary, editorial, visual, and commercial know-how into an editable publishing workflow directed by an AI agent. It helps you move from an idea to researched, written, designed, checked, and packaged books without starting each stage from scratch. It is a set of methods, contracts, and tools you can inspect and adapt, rather than a traditional app.

## Core capabilities

<p align="center"><img src="assets/branding/capabilities.png" alt="BookProfit Engine capabilities: research, writing, design, bilingual production, book formats, and marketing" width="100%"></p>

## What makes it different?

- **Writing craft:** professional writing techniques, literary styles and devices, narrative structure, and endings that resolve and connect the book's ideas.
- **Commercial research:** evidence-led opportunities, audience and genre analysis, positioning, and metadata for each market.
- **Art direction:** cover concepts, visual hierarchy, final JPG/PDF artwork, and separate artistic and technical quality gates.
- **Bilingual production:** independent English and Spanish editions, with localization and consistency checks.
- **Production and launch materials:** layout and export for eBook and print, A+ content, Amazon Ads research, and a publication guide.
- **Editorial quality control:** source records, approvals, file checks, and review of the exact deliverables before release.

## From prompt to publication

<p align="center"><img src="assets/branding/workflow.png" alt="BookProfit Engine workflow from research and writing through design, localization, delivery, and marketing" width="100%"></p>

Your agent coordinates the relevant stages using `editorial/`, `templates/`, and `tools/`. Research informs the brief; writing and editing precede localization and design; layout, export, marketing assets, and quality checks lead to a delivery package. Publishing and paid campaigns require your authorization.

## Quick start

1. **Download or clone** the repository when it is available. Open its folder as your workspace.
2. **Open the folder** with Codex, Claude Code, or Antigravity. `AGENTS.md` contains the agent instructions; `CLAUDE.md` is the Claude Code entry point.
3. **Connect available tools** if they help your project. The agent checks what actually works and explains optional integrations; you need not connect everything.
4. **Initialize:** ask your agent to follow the first-start procedure.
5. **Set your preferences:** choose where finished books go, your author name or pen name, and any editorial preferences not already provided. With your authorization, the agent stores them in the ignored private file `EDITORIAL.local.md`. Do not provide passwords or tokens. English and Spanish are the default editions unless you choose otherwise.
6. **Create your first book:** choose an opportunity search, a genre or topic investigation, or a concept you already have. The agent uses the existing methods and records book-specific decisions in `BOOK_BRIEF.md`.

<p align="center"><strong><code>Initialize BookProfit Engine.</code></strong></p>

The repository folder is the working location. Final books go to the destination you choose. Existing tools accept location parameters. The agent reuses `EDITORIAL.local.md` on later projects; you can change preferences through direct instructions. It requests approval before publication, spending, or other reserved actions.

## Example prompts

> Initialize BookProfit Engine. Help me discover commercial opportunities for practical books.

> Research the viability of a book in [genre or topic] for [audience and market].

> I want to create a book about [concept]. Use [author name or pen name] and deliver the finished files to [location].

## Tools and integrations

You bring your own accounts, models, plugins, and connectors. Depending on your agent and environment, optional tools may include web research, image generation, Canva, or layout and export software; Photopea is not required. The agent verifies availability before relying on a tool and explains what is limited when it is absent. No personal connection from the original creator is required.

For the included Python export and validation scripts, use Python 3 with the packages actually imported by the selected script (commonly python-docx, Pillow, pypdf, and reportlab). Ask for authorization through your agent's native permission mechanism before installing anything. Microsoft Word and Photopea are optional. Covers can be made with authorized Canva, Photopea in a browser, Photoshop, an available image generator, or local graphics tools; the final JPG/PDF files must pass the same V3 checks. Kindle editions require the free [Kindle Previewer from Amazon](https://kdp.amazon.com/en_US/help/topic/G202131170) for conversion and a short visual check of each final EPUB. The agent checks existing installations and permissions first; if unavailable, it keeps only the EPUB validation pending while continuing other work.

## Video tutorial

<p align="center"><strong>Coming soon — Full installation and publishing tutorial.</strong></p>

## Make it your own

The Markdown files and editorial methods are editable. Adapt the workflow, preferences, formats, and procedures to your needs, subject to the future license; no license has been defined yet. Results vary with the agent and available tools. There is no promise of permanent maintenance, commercial results, or universal compatibility. Rules of KDP and other external platforms can change and should be checked when relevant.

---

## Support the project

<p align="center"><strong>⭐ If BookProfit Engine helps you build your publishing business, give this repository a star.</strong></p>

<p align="center"><strong>Created by Nico Quindt.</strong></p>
