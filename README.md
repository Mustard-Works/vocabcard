<!--
README standard. `python3 .agents/scripts/hyper_readme.py check` reads this file.
Built and Features name v0.1.0 while docs/ROADMAP.md lists it as Planned: v0.1.0 is code-complete
and pushed but not tagged or released, so it is Built here and Planned there until the tag exists.
-->

<div align="center">
    <img src="media/icon-256.webp" alt="VocabCard icon" width="128"/>
    <h1>VocabCard</h1>
    <h3><em>Printable two-sided vocabulary flashcards, one duplex sheet per week</em></h3>
</div>

<p align="center">
    <img src="media/banner-1280.webp" alt="VocabCard banner" width="640"/>
</p>

<!-- hacf:pitch -->
<p align="center">
    <strong>VocabCard is a Claude Code plugin that turns a word list into print-ready, duplex flashcards. It keeps every deck as a YAML record you can review and re-render, and covers the path from a sourced word list to a cut-and-fold sheet:</strong>
</p>

<!-- one bullet per released version, oldest first -->
- A repository that loads as a Claude Code plugin, with the REUSE licensing layer and a validated deck format (v0.1.0).
<!-- /hacf:pitch -->

<p align="center">
    <a href="https://github.com/Mustard-Works/vocabcard/commits/main"><img src="https://img.shields.io/badge/built-v0.1.0-blue" alt="Built"/></a>
    <a href="https://github.com/Mustard-Works/vocabcard/stargazers"><img src="https://img.shields.io/github/stars/Mustard-Works/vocabcard?style=social" alt="GitHub stars"/></a>
    <a href="https://github.com/Mustard-Works/vocabcard/blob/main/LICENSE"><img src="https://img.shields.io/github/license/Mustard-Works/vocabcard" alt="License"/></a>
</p>

---

## Table of Contents

- [🤔 What is VocabCard?](#-what-is-vocabcard)
- [✨ Features](#-features)
- [⚡ Get Started](#-get-started)
- [📚 Core Architecture](#-core-architecture)
- [📂 Directory Structure](#-directory-structure)
- [🛠️ Development](#️-development)
- [🗺️ Roadmap](#️-roadmap)
- [📚 References](#-references)
- [📄 License](#-license)

## 🤔 What is VocabCard?

A week of vocabulary study is a small, fixed thing: a handful of words, one sheet, two sides. VocabCard keeps
that unit as a YAML deck — each card carrying its definition, an example sentence, and where both came from —
so a deck can be reviewed and corrected before anything is printed, and re-rendered the same way next week.

The renderer that follows turns a deck into a duplex PDF: word-only fronts, backs mirrored on the long edge so
they flip into place, dashed scissor lines, and a fit report for every page.

## ✨ Features

### Repo Scaffold, REUSE Licensing & Deck Schema (v0.1.0)
- **Claude Code plugin layout**: marketplace and plugin manifests, so the repository installs like any other plugin.
- **REUSE 3.2/3.3 licensing**: `REUSE.toml` plus `LICENSES/`, with an SPDX licence and a copyright line on every tracked file.
- **`deck.schema.json`**: the deck format — cards, grade bands, per-card approval hashes and nested provenance metadata.
- **`validate.py`**: validates a deck against the schema and exits 1 with one `<json-path>: <message>` line per failure.
- **`DATA_ATTRIBUTION.md`**: every lexical source named with the check behind each statement about it.

## ⚡ Get Started

### 1. Prerequisites

- Python 3.10 or newer, and [uv](https://docs.astral.sh/uv/).

### 2. Install

```sh
git clone https://github.com/Mustard-Works/vocabcard.git
cd vocabcard
uv sync
```

Dependencies are declared in `pyproject.toml` and pinned by the committed `uv.lock`; there are no
`requirements*.txt` files.

### 3. Validate a deck

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
```

It exits 0 on a valid deck, and 1 printing one line per failure.

## 📚 Core Architecture

A deck is a YAML file validated against `deck.schema.json`. The schema and `validate.py` are the only moving
parts at v0.1.0: they say what a valid deck is and say so with a path to the offending field. Ingestion
(v0.2.0), disambiguation and approval (v0.3.0), and rendering (v0.4.0) add scripts either side of that
contract without changing it.

Grade bands set the grid and the weekly word count: k-2 2x2 and 4 words, 3-5 2x3 and 6, 6-8 and 9-12 2x4
and 8, college 2x5 and 10, gre 2x6 and 12. US Letter is the default paper size; A4 is available.

## 📂 Directory Structure

- `plugins/vocabcard/` - the plugin: its manifest, `skills/vocab-core/` and the deck schema.
- `missions/` - the mission and slice records for the versions in the roadmap.
- `spec/` - the compiled specification the missions are built from.
- `lore/` and `lore_hypergraph.yml` - the project's decision and fact records.
- `docs/handoff/` - the per-version briefs and the living master plan.
- `tests/` - unit tests, run through the locked environment.

## 🛠️ Development

This project is built with the Hypergraph Agentic Coding Framework (HACF) as its toolchain.

Run the gates through the locked environment:

```sh
uv run pytest tests/test_schema.py
uv run ruff check .
uv run ruff format --check .
```

## 🗺️ Roadmap

The plan is kept in [docs/ROADMAP.md](docs/ROADMAP.md).

### Built
- v0.1.0: Repo Scaffold, REUSE Licensing & Deck Schema

### Planned
- v0.2.0: Kaikki.org Indexer & Fallback Ingestion
- v0.3.0: Grade-Level Disambiguation, Linter & Approval Hash
- v0.4.0: Duplex PDF Renderer & Fit Reporting
- v0.5.0: Claude Code Plugin Skills Chain
- v0.6.0: Starter Grade-Band Example Decks
- v1.0.0: Production Release & CI Integration

v0.2.0 is in progress: the Kaikki.org indexer and its fallbacks are the slice being built now.

## 📚 References

None are cited.

## 📄 License

Code, schemas, templates and documentation are licensed under the terms of the MIT open source license; refer
to [LICENSE](./LICENSE) for the full terms. Wiktionary-derived decks and the PDFs made from them carry
CC-BY-SA 4.0, and every licence used is recorded in `LICENSES/` with obligations tracked by
[REUSE](https://reuse.software/). [DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md) names each lexical source.
