#!/usr/bin/env python3
"""Render an approved VocabCard deck to a duplex-printable sheet.

Usage:
    python3 render_duplex.py <deck.yaml> --out <dir> [--preview <n>] [--chromium <path>]

The sheet is the product of ``templates/card_sheet.html`` and ``templates/styles.css``:
two pages per sheet (fronts row-major, backs mirrored cell-for-cell), a colophon band
under both, and a fit report that decides whether the run is printable. The deck is the
single source of truth for page size, grid, type scale and theme; there is no geometry
override flag.

What this module refuses, one stderr line each and nothing written (§5.8, R-11):

* a deck with no cards;
* a ``print.grid`` that is not ``2xN``;
* ``print.cards_per_page`` above the grid's ``2xN`` capacity;
* a card whose ``example_sentence`` is empty;
* a card whose ``approval_hash`` is null (``--preview <n>`` is the one path that renders
  an unapproved card).

A ``theme: dark`` print run exits 2 with the §5.5 line and writes only ``<deck>.html``;
``--preview`` renders a dark card at page geometry. Exit codes: 0 printed and ``pass``
true, 1 a deck, browser, font, fit, colophon or clearance failure, 2 usage including the
dark refusal. The report is written even when ``pass`` is false, so the failing sheet can
be looked at.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import importlib.util
import io
import json
import os
import re
import string
import subprocess
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any, NamedTuple

SCRIPT_DIR = Path(__file__).resolve().parent
PLUGIN_DIR = SCRIPT_DIR.parent
TEMPLATE_DIR = PLUGIN_DIR / "templates"
FONT_DIR = PLUGIN_DIR / "fonts"
CARD_SHEET = TEMPLATE_DIR / "card_sheet.html"
STYLESHEET = TEMPLATE_DIR / "styles.css"

FIT_SCHEMA = "vocabcard.fit/v1"
PROG = "render_duplex.py"

# §5.5: the dark refusal is exactly one line, and this is its text after the program name.
DARK_REFUSAL = (
    'deck theme "dark" is screen-only; print themes are color and mono; '
    "use --preview <n> for a dark card"
)

# R-18: the colophon's painted ink must clear a printer's unprintable bottom margin.
# 0.20in (5.08mm) sits 0.03in above the widest manufacturer-documented hardware margin
# (Brother HL-5470DW and HL-1650/1670N: 0.16-0.17in) and 0.0422in below the measured
# worst case (0.2422in), so the gate refuses a colophon a common laser would clip without
# refusing the sheet the design actually makes. 0.25in is a driver clip default, not the floor.
COLOPHON_CLEARANCE_FLOOR_IN = 0.20
# R-18: a pixel counts as ink when its luma differs from the theme's paper by more than
# this many levels. On the colour theme (paper luma 252.9, muted ink luma 101.4) 8.0 is
# ~5% ink coverage; the OPR.0.4.0.2 audit's |ΔRGB| sum > 24 is the same 5.25% edge, so
# the two readings of one glyph agree.
CLEARANCE_LUMA_THRESHOLD = 8.0
# R-18: the band strip is rasterised at this many device pixels per CSS pixel.
CLEARANCE_SCALE = 4
PX_PER_IN = 96.0

# The four faces the sheet uses, in the order the report names their digests (§5.6, R-01).
FACES: tuple[tuple[str, str, str, str, str], ...] = (
    (
        "atkinson-regular",
        "Atkinson Hyperlegible",
        "400",
        "normal",
        "atkinson-hyperlegible/AtkinsonHyperlegible-Regular.ttf",
    ),
    (
        "atkinson-bold",
        "Atkinson Hyperlegible",
        "700",
        "normal",
        "atkinson-hyperlegible/AtkinsonHyperlegible-Bold.ttf",
    ),
    (
        "source-serif-roman",
        "Source Serif 4",
        "200 900",
        "normal",
        "source-serif-4/SourceSerif4-VF.ttf",
    ),
    (
        "source-serif-italic",
        "Source Serif 4",
        "200 900",
        "italic",
        "source-serif-4/SourceSerif4-Italic-VF.ttf",
    ),
)

# R-05: a known CC licence prints as its full https:// URL; any other value prints verbatim.
LICENCES: dict[str, tuple[str, str]] = {
    "CC-BY-SA-4.0": ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    "CC-BY-4.0": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
    "CC0-1.0": ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/"),
}

# The example provenance that owes a printed credit (§5.7, US5).
EXAMPLE_CREDITS: tuple[tuple[str, str], ...] = (
    ("oewn-2026", "Open English WordNet team and Princeton WordNet (CC BY 4.0)"),
    ("tatoeba-cc0", "Tatoeba contributors (CC0 1.0)"),
)
DEFINITION_CREDIT = "definitions: Wiktionary contributors via kaikki.org"


class Refusal(Exception):
    """A named refusal: one stderr line, one exit code, nothing written (§5.8)."""

    def __init__(self, message: str, exit_code: int = 1) -> None:
        """Record the one-line reason and the exit code the run returns."""
        super().__init__(message)
        self.message = message
        self.exit_code = exit_code


class PageSize(NamedTuple):
    """One paper size: its CSS spelling, its @page box and its measurement in px."""

    key: str
    css: str
    css_width: str
    css_height: str
    width_pt: float
    height_pt: float
    width_px: float
    height_px: float


PAGE_SIZES: dict[str, PageSize] = {
    "letter": PageSize("letter", "8.5in 11in", "8.5in", "11in", 612.0, 792.0, 8.5 * 96, 11 * 96),
    "a4": PageSize(
        "a4",
        "210mm 297mm",
        "210mm",
        "297mm",
        595.28,
        841.89,
        210 / 25.4 * 96,
        297 / 25.4 * 96,
    ),
}


class Layout(NamedTuple):
    """The sheet a deck asks for: page, grid shape, placement count and type."""

    page_size: str
    page: PageSize
    grid: str
    columns: int
    rows: int
    cards_per_page: int
    type_scale: str
    theme: str


# --------------------------------------------------------------------------- #
# Pure geometry (§5.4)
# --------------------------------------------------------------------------- #


def front_cell(row: int, column: int, columns: int) -> int:
    """Return the cell position a front page prints row-major."""
    return row * columns + column


def back_cell(row: int, column: int, columns: int) -> int:
    """Return the cell position a back page prints: the row mirrored left to right.

    Only the position mirrors; the text itself prints upright (US1).
    """
    return row * columns + (columns - 1 - column)


def parse_grid(value: Any) -> tuple[int, int]:
    """Return ``(columns, rows)`` for a ``2xN`` grid, refusing anything else (R-11)."""
    if not isinstance(value, str):
        raise Refusal(f"print.grid {value!r} is not a 2xN grid")
    match = re.fullmatch(r"2x([1-9][0-9]*)", value.strip())
    if match is None:
        raise Refusal(f'print.grid "{value}" is not a 2xN grid')
    return 2, int(match.group(1))


def sheet_count(card_count: int, cards_per_page: int) -> int:
    """Return how many sheets a deck needs; a sheet is always exactly two pages."""
    return max(1, -(-card_count // cards_per_page))


# --------------------------------------------------------------------------- #
# The deck: one loader, then the named preconditions (§5.8, R-11)
# --------------------------------------------------------------------------- #

_VALIDATE: ModuleType | None = None


def validate_module() -> ModuleType:
    """Import ``validate.py`` by path so the deck goes through the one pinned loader."""
    global _VALIDATE
    if _VALIDATE is None:
        path = SCRIPT_DIR / "validate.py"
        spec = importlib.util.spec_from_file_location("vocabcard_validate", path)
        if spec is None or spec.loader is None:  # pragma: no cover - a broken install
            raise Refusal(f"cannot import the deck loader at {path}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        _VALIDATE = module
    return _VALIDATE


_LINT: ModuleType | None = None
_LINT_REFUSAL: str | None = None


def lint_module() -> ModuleType:
    """Import ``lint.py`` by path, so the text-budget rule is one implementation (§5.4).

    The module is registered under ``vocabcard_lint`` before it runs, so every caller that asks
    for that name — a test, or this module twice — receives one module object and not a second
    copy of its functions. Importing it registers ``approval_hash``, which imports
    ``ruamel.yaml`` at module level; that dependency is already the chain's (the seal runs in
    ``.venv``) and is recorded in the slice's note. A module that cannot be imported, or that
    exports no ``split_rule``, is a **named refusal**: the gate is never silently skipped.
    """
    global _LINT, _LINT_REFUSAL
    if _LINT is not None:
        return _LINT
    if _LINT_REFUSAL is not None:
        raise Refusal(_LINT_REFUSAL)
    path = SCRIPT_DIR / "lint.py"
    created = False
    try:
        module = sys.modules.get("vocabcard_lint")
        if module is None:
            spec = importlib.util.spec_from_file_location("vocabcard_lint", path)
            if spec is None or spec.loader is None:  # pragma: no cover - a broken install
                raise ImportError(f"no loader for {path}")
            module = importlib.util.module_from_spec(spec)
            sys.modules["vocabcard_lint"] = module
            created = True
            spec.loader.exec_module(module)
        if not callable(getattr(module, "split_rule", None)):
            raise ImportError(f"{path} exports no split_rule")
    except BaseException as error:  # noqa: BLE001 - every failure becomes this one refusal
        if created:
            sys.modules.pop("vocabcard_lint", None)
        _LINT_REFUSAL = (
            f"cannot import the text-budget rule at {path}: {type(error).__name__}: {error}; "
            "no split term was applied, so this deck is not renderable"
        )
        raise Refusal(_LINT_REFUSAL) from None
    _LINT = module
    return module


def __getattr__(name: str) -> Any:
    """Expose ``split_rule`` lazily as the linter's own function object (PEP 562).

    ``render_duplex.split_rule is lint.split_rule`` is the one-implementation assertion: the
    renderer must gate with the linter's object, never with a copy of its constants. The import
    is deferred to the first use, so importing this module never depends on the rule module
    loading and a broken rule module is the named refusal above rather than a traceback.
    """
    if name == "split_rule":
        return lint_module().split_rule
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def load_deck(path: Path) -> dict[str, Any]:
    """Load a deck through ``validate.load_deck``; a parse error is a named refusal."""
    document, error = validate_module().load_deck(path)
    if error is not None:
        raise Refusal(error)
    if not isinstance(document, dict):  # pragma: no cover - the loader returns a mapping
        raise Refusal(f"deck {path} did not parse to a mapping")
    return document


def require_cards(deck: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Return the deck's cards, refusing an empty deck or an empty example sentence."""
    cards = deck.get("cards")
    if not isinstance(cards, list) or not cards:
        raise Refusal("deck has no cards")
    for card in cards:
        example = card.get("example_sentence") if isinstance(card, dict) else None
        if not isinstance(example, str) or not example.strip():
            number = card.get("n") if isinstance(card, dict) else "?"
            raise Refusal(f"card {number} has an empty example_sentence")
    return cards


def require_approved(cards: Sequence[Mapping[str, Any]]) -> None:
    """Refuse the first card with no approval hash; preview is the one exception (US9)."""
    for card in cards:
        if card.get("approval_hash") is None:
            raise Refusal(
                f"card {card.get('n')} is not approved (approval_hash is null); "
                f"use --preview {card.get('n')} to render it"
            )


def read_layout(deck: Mapping[str, Any]) -> Layout:
    """Read the sheet's geometry from the deck; the deck is the only source (§5.8)."""
    print_block = deck.get("print")
    if not isinstance(print_block, dict):
        raise Refusal("deck has no print block")
    page_size = print_block.get("page_size")
    if page_size not in PAGE_SIZES:
        raise Refusal(f'print.page_size "{page_size}" is not letter or a4')
    columns, rows = parse_grid(print_block.get("grid"))
    cards_per_page = print_block.get("cards_per_page")
    if not isinstance(cards_per_page, int) or isinstance(cards_per_page, bool):
        raise Refusal("print.cards_per_page is not an integer")
    if cards_per_page < 1:
        raise Refusal(f"print.cards_per_page {cards_per_page} is below 1")
    capacity = columns * rows
    if cards_per_page > capacity:
        raise Refusal(
            f"print.cards_per_page {cards_per_page} exceeds the {columns}x{rows} grid "
            f"capacity of {capacity}"
        )
    return Layout(
        page_size=str(page_size),
        page=PAGE_SIZES[page_size],
        grid=f"{columns}x{rows}",
        columns=columns,
        rows=rows,
        cards_per_page=cards_per_page,
        type_scale=str(print_block.get("type_scale")),
        theme=str(print_block.get("theme")),
    )


def split_block(layout: Layout) -> dict[str, Any]:
    """Return the report's ``split`` block for one layout, refusing an unmeasured pair (§5.4).

    Every rendered deck carries the rule's number, so ``applied`` is always true and the vacuous
    ``applied: false`` case is gone (R-11). A pair the capacity table never measured has no
    number, and the linter makes that an error (R-06), so the renderer refuses rather than
    reporting a gate it did not apply: an ungated deck must not reach paper.
    """
    lint = lint_module()
    budget = lint.text_budget(layout.grid, layout.type_scale)
    if budget is None:
        measured = ", ".join(f"{grid}/{scale}" for grid, scale in lint.BUDGET_CHARS)
        raise Refusal(
            f"no text budget measured for {layout.grid}/{layout.type_scale}; the measured pairs "
            f"are {measured} — the split gate cannot be applied, so this deck is not renderable"
        )
    return {
        "rule": lint.SPLIT_RULE,
        "applied": True,
        "budget_chars": budget,
        "floors": {
            "definition_chars": lint.DEFINITION_FLOOR_CHARS,
            "example_words": lint.EXAMPLE_FLOOR_WORDS,
        },
    }


# --------------------------------------------------------------------------- #
# The colophon (§5.7, US5, R-02, R-04, R-05)
# --------------------------------------------------------------------------- #


def licence_line(value: Any) -> str:
    """Render a deck's licence as a name and its full https:// URL, or verbatim (R-05)."""
    text = str(value).strip()
    key = re.sub(r"[\s_]+", "-", text).upper()
    if key in LICENCES:
        name, url = LICENCES[key]
        return f"{name} — {url}"
    return text


def credit_line(cards: Sequence[Mapping[str, Any]]) -> str:
    """Return the credits the deck's own provenance owes, and no others (US5)."""
    parts = [DEFINITION_CREDIT]
    sources = {
        card.get("provenance", {}).get("example_source")
        for card in cards
        if isinstance(card.get("provenance"), dict)
    }
    examples = [credit for source, credit in EXAMPLE_CREDITS if source in sources]
    if examples:
        parts.append("examples: " + ", ".join(examples))
    return " · ".join(parts)


def week_label(cards: Sequence[Mapping[str, Any]]) -> str:
    """Return ``Week N`` for one teaching week and ``Weeks A–B`` for a range."""
    weeks = sorted({int(card["week"]) for card in cards})
    if len(weeks) == 1:
        return f"Week {weeks[0]}"
    return f"Weeks {weeks[0]}–{weeks[-1]}"


def colophon_left(deck: Mapping[str, Any], cards: Sequence[Mapping[str, Any]]) -> str:
    """The reserved identification zone: wordmark, title, band, week(s), card count."""
    return (
        f"<b>VOCABCARD</b> · {html.escape(str(deck.get('title', '')))} · "
        f"{html.escape(str(deck.get('grade_band', '')))} · {week_label(cards)} · "
        f"{len(cards)} cards"
    )


def colophon_right(deck: Mapping[str, Any], cards: Sequence[Mapping[str, Any]]) -> str:
    """The credit zone: the licence with its full URL, then the derived credits."""
    policy = deck.get("source_policy")
    licence = policy.get("license") if isinstance(policy, dict) else ""
    return f"{html.escape(licence_line(licence))} · {html.escape(credit_line(cards))}"


# --------------------------------------------------------------------------- #
# The sheet's DOM (§5.3, §5.4, §5.9)
# --------------------------------------------------------------------------- #


def _card_at(
    cards: Sequence[Mapping[str, Any]], sheet: int, slot: int, cards_per_page: int
) -> Mapping[str, Any] | None:
    """Return the card in a sheet's slot, or ``None`` for a blank cell."""
    if slot >= cards_per_page:
        return None
    index = sheet * cards_per_page + slot
    if index >= len(cards):
        return None
    return cards[index]


def front_cells(cards: Sequence[Mapping[str, Any]], sheet: int, layout: Layout) -> str:
    """Render one front page's cells, row-major, with the word as its only content."""
    cells: list[str] = []
    for row in range(layout.rows):
        for column in range(layout.columns):
            slot = front_cell(row, column, layout.columns)
            card = _card_at(cards, sheet, slot, layout.cards_per_page)
            if card is None:
                cells.append('<div class="cell front-cell"></div>')
            else:
                cells.append(
                    f'<div class="cell front-cell" data-card="{card["n"]}">'
                    f'<span class="word">{html.escape(str(card["word"]))}</span></div>'
                )
    return "\n    ".join(cells)


def back_cells(cards: Sequence[Mapping[str, Any]], sheet: int, layout: Layout) -> str:
    """Render one back page's cells: every cell position holds the mirrored card."""
    cells: list[str] = []
    for row in range(layout.rows):
        for column in range(layout.columns):
            slot = back_cell(row, column, layout.columns)
            card = _card_at(cards, sheet, slot, layout.cards_per_page)
            if card is None:
                cells.append('<div class="cell back-cell"></div>')
            else:
                cells.append(
                    f'<div class="cell back-cell" data-card="{card["n"]}">'
                    f'<p class="def">{html.escape(str(card["definition"]))}</p>'
                    f'<p class="ex">{html.escape(str(card["example_sentence"]))}</p></div>'
                )
    return "\n    ".join(cells)


def cut_lines(rows: int) -> str:
    """Render the N−1 interior row cuts at y = k·H/N (§5.3)."""
    return "\n".join(
        f'    <div class="cut-h" style="top: calc((100% - var(--band-h)) * {k} / {rows})"></div>'
        for k in range(1, rows)
    )


_FRAGMENT_COMMENT = re.compile(r"<!--.*?-->", re.S)


def fragment_body(template: str) -> str:
    """Drop the fragment's own documentation comment before its placeholders are filled.

    The template's header lists its placeholders with a ``$`` sigil, so filling the raw
    file would expand ``$cells`` inside that comment and duplicate a page's markup into
    the written document. The comment is for whoever maintains the template; the sheet
    does not carry it.
    """
    return _FRAGMENT_COMMENT.sub("", template)


def fill_sheet(template: str, *, layout: Layout, cells: str, colophon: tuple[str, str]) -> str:
    """Fill one page of ``card_sheet.html``: theme, scale, cells, cuts and colophon."""
    return string.Template(fragment_body(template)).substitute(
        theme_class=f"theme-{layout.theme}",
        scale_class=f"scale-{layout.type_scale}",
        cells=cells,
        cut_h_lines=cut_lines(layout.rows),
        colophon_left=colophon[0],
        colophon_right=colophon[1],
        font_base=FONT_DIR.as_uri(),
    )


def absolutise_font_srcs(document: str, fonts: Path) -> tuple[str, list[str]]:
    """Rewrite every ``url(...)`` in the document to an absolute ``file://`` URL (R-06).

    The template already builds each ``@font-face`` src from ``$font_base``; this pass is
    what makes the rule true for any relative path a future template might carry, and it
    returns the sources the font gate names when a face does not load.
    """

    def replace(match: re.Match[str]) -> str:
        raw = match.group(1)
        if raw.startswith(("file:", "data:")):
            return match.group(0)
        path = Path(raw)
        if not path.is_absolute():
            path = fonts / raw
        return f'url("{path.resolve().as_uri()}")'

    rewritten = re.sub(r'url\("([^"]*)"\)', replace, document)
    return rewritten, re.findall(r'url\("(file:[^"]*)"\)', rewritten)


def build_document(pages: Sequence[str], layout: Layout, title: str) -> str:
    """Wrap the filled pages in the self-contained document the renderer measures (R-06)."""
    stylesheet = STYLESHEET.read_text(encoding="utf-8")
    overrides = f""":root {{
  --page-w: {layout.page.css_width};
  --page-h: {layout.page.css_height};
  --cols: {layout.columns};
  --rows: {layout.rows};
  /* §5.5: a wrapped credit line may tighten to 1.0 to clear the unprintable margin. */
  --colophon-lh: 1.0;
}}

/* R-08: the measurement state top-aligns every back cell, so the first measurement is
   the true overflow and not the half a centred flex box hides. */
.back-cell.measure {{ justify-content: flex-start; }}

@media print {{
  .sheet {{ break-after: page; }}
  .sheet:last-of-type {{ break-after: auto; }}
}}"""
    head = (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        f"<title>VocabCard — {html.escape(title)}</title>\n"
        f"<style>@page {{ size: {layout.page.css}; margin: 0; }}</style>\n"
        f"<style>\n{stylesheet}\n{overrides}\n</style>\n"
        "</head>\n"
        f'<body class="theme-{layout.theme} scale-{layout.type_scale}">\n'
    )
    return head + "\n".join(pages) + "\n</body>\n</html>\n"


def build_print_document(
    deck: Mapping[str, Any], cards: Sequence[Mapping[str, Any]], layout: Layout
) -> str:
    """Build the whole duplex document: one front and one back page per sheet."""
    template = CARD_SHEET.read_text(encoding="utf-8")
    colophon = (colophon_left(deck, cards), colophon_right(deck, cards))
    pages: list[str] = []
    for sheet in range(sheet_count(len(cards), layout.cards_per_page)):
        pages.append(
            fill_sheet(
                template,
                layout=layout,
                cells=front_cells(cards, sheet, layout),
                colophon=colophon,
            )
        )
        pages.append(
            fill_sheet(
                template,
                layout=layout,
                cells=back_cells(cards, sheet, layout),
                colophon=colophon,
            )
        )
    return build_document(pages, layout, str(deck.get("title", "")))


def build_preview_document(
    card: Mapping[str, Any],
    index: int,
    deck: Mapping[str, Any],
    cards: Sequence[Mapping[str, Any]],
    layout: Layout,
) -> str:
    """Build the preview sheet: one card as its back face, at its own print cell (R-12).

    The PNG is the whole sheet, so the card is measured against real cell geometry: a
    dark preview cannot hide an overflow that a colour print would hit (§5.10).
    """
    template = CARD_SHEET.read_text(encoding="utf-8")
    slot = index % layout.cards_per_page
    target_row, target_column = divmod(slot, layout.columns)
    cells: list[str] = []
    for row in range(layout.rows):
        for column in range(layout.columns):
            if (row, column) == (target_row, target_column):
                cells.append(
                    f'<div class="cell back-cell" data-card="{card["n"]}">'
                    f'<p class="def">{html.escape(str(card["definition"]))}</p>'
                    f'<p class="ex">{html.escape(str(card["example_sentence"]))}</p></div>'
                )
            else:
                cells.append('<div class="cell back-cell"></div>')
    page = fill_sheet(
        template,
        layout=layout,
        cells="\n    ".join(cells),
        colophon=(colophon_left(deck, cards), colophon_right(deck, cards)),
    )
    return build_document([page], layout, str(deck.get("title", "")))


# --------------------------------------------------------------------------- #
# The browser (R-13)
# --------------------------------------------------------------------------- #

_BUILD_DIR = re.compile(r"(chromium_headless_shell|chromium)-(\d+)")


def _executable_in(entry: Path, headless_shell: bool) -> Path | None:
    """Return the executable inside one cached build directory, or ``None``."""
    pattern = (
        "*/chrome-headless-shell" if headless_shell else "*/Chromium.app/Contents/MacOS/Chromium"
    )
    for executable in sorted(entry.glob(pattern)):
        if executable.is_file():
            return executable
    return None


def _with_build(path: Path) -> tuple[Path, int | None]:
    """Pair an explicit executable with the cache build its path names, if any."""
    for part in reversed(path.resolve().parts):
        match = _BUILD_DIR.fullmatch(part)
        if match is not None:
            return path.resolve(), int(match.group(2))
    return path.resolve(), None


def resolve_browser(explicit: str | None, environ: Mapping[str, str]) -> tuple[Path, int | None]:
    """Resolve Chromium: the flag, then ``$PLAYWRIGHT_CHROMIUM``, then the cache (R-13).

    The build is compared as an integer, so ``chromium-999`` never outranks
    ``chromium-1223``; on a tie between the two prefixes ``chromium_headless_shell``
    wins. Nothing here downloads a browser or runs ``playwright install``.
    """
    if explicit is not None:
        path = Path(explicit).expanduser()
        if not path.is_file() or not os.access(path, os.X_OK):
            raise Refusal(f"--chromium {explicit} is not an executable file")
        return _with_build(path)
    from_env = environ.get("PLAYWRIGHT_CHROMIUM")
    if from_env:
        path = Path(from_env).expanduser()
        if not path.is_file() or not os.access(path, os.X_OK):
            raise Refusal(f"$PLAYWRIGHT_CHROMIUM {from_env} is not an executable file")
        return _with_build(path)
    cache = Path(
        environ.get("PLAYWRIGHT_BROWSERS_PATH")
        or Path.home() / "Library" / "Caches" / "ms-playwright"
    )
    found: list[tuple[int, int, Path]] = []
    if cache.is_dir():
        for entry in sorted(cache.glob("chromium*")):
            match = _BUILD_DIR.fullmatch(entry.name)
            if match is None:
                continue
            headless_shell = match.group(1) == "chromium_headless_shell"
            executable = _executable_in(entry, headless_shell)
            if executable is not None:
                found.append((int(match.group(2)), 1 if headless_shell else 0, executable))
    if not found:
        raise Refusal(
            f"no Chromium build under {cache}; pass --chromium <path> or set "
            "$PLAYWRIGHT_CHROMIUM (this renderer never downloads one)"
        )
    found.sort()
    build, _, executable = found[-1]
    return executable.resolve(), build


def browser_version(executable: Path, build: int | None) -> str:
    """Pin the resolved build and its ``--version`` string for the report (R-09, R-13)."""
    try:
        result = subprocess.run(
            [str(executable), "--version"],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        version = "unknown"
    else:
        lines = (result.stdout or result.stderr).strip().splitlines()
        version = lines[0].strip() if lines else "unknown"
    build_label = f"build {build}" if build is not None else "build unknown"
    return f"{build_label} · {version}"


# --------------------------------------------------------------------------- #
# The gate in the browser: fonts, measurement, the colophon (R-01, R-08, §5.6)
# --------------------------------------------------------------------------- #

FONT_STATUS_JS = """
async () => {
  const faces = [...document.fonts];
  for (const face of faces) {
    if (face.status !== 'loaded') {
      try { await face.load(); } catch (error) { /* status settles as 'error' */ }
    }
  }
  return faces.map(face => ({
    family: face.family,
    weight: face.weight,
    style: face.style,
    status: face.status,
  }));
}
"""

WIDTH_PROBE_JS = """
() => {
  const rootStyle = getComputedStyle(document.documentElement);
  const probe = (stack) => {
    const parts = stack.split(',').map(part => part.trim()).filter(Boolean);
    const span = document.createElement('span');
    span.textContent = 'The quick brown fox jumps over the lazy dog 0123456789';
    span.style.cssText = 'position:absolute;left:-10000px;top:0;visibility:hidden;' +
      'font-size:40px;font-weight:400;font-style:normal;white-space:nowrap;';
    document.body.appendChild(span);
    span.style.fontFamily = stack;
    const declared = span.getBoundingClientRect().width;
    span.style.fontFamily = parts.slice(1).join(', ') || 'serif';
    const fallback = span.getBoundingClientRect().width;
    span.remove();
    const family = (parts[0] || '').replace(/^["']|["']$/g, '');
    return {family: family, declared: declared, fallback: fallback};
  };
  return {
    front: probe(rootStyle.getPropertyValue('--face-front').trim()),
    back: probe(rootStyle.getPropertyValue('--face-back').trim()),
  };
}
"""

OVERFLOW_JS = """
els => els.map(el => Math.ceil(Math.max(0,
    el.scrollHeight - el.clientHeight,
    el.scrollWidth - el.clientWidth)))
"""


def face_sources() -> dict[tuple[str, str, str], str]:
    """Return each required face's absolute src, keyed by (family, weight, style)."""
    return {
        (family, weight, style): (FONT_DIR / relative).resolve().as_uri()
        for _, family, weight, style, relative in FACES
    }


def check_fonts(page: Any) -> None:
    """Require the four faces loaded and catch an undeclared family by width (R-01, US8).

    ``document.fonts.check()`` alone returns true for a family that was never declared,
    so the status of each declared face is checked and each family's measured width is
    compared with the same stack minus that family: an undeclared family measures
    exactly like its fallback.
    """
    reported = page.evaluate(FONT_STATUS_JS)
    statuses = {
        (face["family"], str(face["weight"]), face["style"]): face["status"] for face in reported
    }
    sources = face_sources()
    for key, src in sources.items():
        status = statuses.get(key)
        if status != "loaded":
            family, weight, style = key
            state = "not declared" if status is None else status
            raise Refusal(
                f'font face "{family}" {weight} {style} did not load (status: {state}); src {src}'
            )
    probes = page.evaluate(WIDTH_PROBE_JS)
    for side, probe in probes.items():
        if probe["family"] and abs(probe["declared"] - probe["fallback"]) < 0.5:
            raise Refusal(
                f'font family "{probe["family"]}" ({side}) is undeclared: its measured '
                f"width {probe['declared']:.2f}px matches its fallback stack"
            )


def measure_back_cells(page: Any) -> dict[str, int]:
    """Measure every back cell top-aligned, clip the over-long ones, re-measure (§5.6).

    The ``measure`` class top-aligns before the first measurement (R-08), so the number
    is the true overflow; adding ``overlong`` for the print clips the tail and changes
    no number. The larger of the two passes is reported, so neither pass can understate.
    """
    page.eval_on_selector_all(".back-cell", "els => els.forEach(el => el.classList.add('measure'))")
    owners = page.eval_on_selector_all(".back-cell", "els => els.map(el => el.dataset.card || '')")
    first = page.eval_on_selector_all(".back-cell", OVERFLOW_JS)
    page.eval_on_selector_all(
        ".back-cell",
        """(els, overflows) => els.forEach((el, index) => {
            if (overflows[index] > 0) el.classList.add('overlong');
        })""",
        first,
    )
    second = page.eval_on_selector_all(".back-cell", OVERFLOW_JS)
    measured: dict[str, int] = {}
    for owner, before, after in zip(owners, first, second, strict=True):
        if not owner:
            continue
        measured[owner] = max(before, after)
    return measured


def measure_colophon(page: Any) -> int:
    """Measure the band on every page; a non-zero value fails the run (§5.7)."""
    return max(page.eval_on_selector_all(".colophon", OVERFLOW_JS) or [0])


PAPER_JS = """
() => getComputedStyle(document.body).backgroundColor
"""


def _parse_rgb(value: str) -> tuple[int, int, int]:
    """Parse a computed ``rgb(r, g, b)`` paper colour into three ints (R-18)."""
    match = re.fullmatch(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*[\d.]+)?\s*\)", value)
    if match is None:
        raise Refusal(f"cannot measure colophon clearance: unclear paper colour {value!r}")
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def _luma(rgb: Sequence[int]) -> float:
    """Return the Rec. 601 luma of an sRGB triple, on a 0-255 scale (R-18)."""
    red, green, blue = rgb
    return 0.299 * red + 0.587 * green + 0.114 * blue


def measure_colophon_clearance(page: Any) -> float:
    """Return the lowest painted colophon ink's distance to the page edge, in inches.

    R-18: the band's *fit* is ``measure_colophon``; this is its *distance from the
    edge*. Every page is rasterised at device scale 4, its bottom band strip scanned
    bottom-up, and the first row holding ink — a pixel whose luma differs from the
    theme's paper by more than ``CLEARANCE_LUMA_THRESHOLD`` — is the reading. The
    element's box, ``scrollHeight`` and the last line box are not the measurement: the
    glyph descent reaches below the box slice 01 asserts. The worst page is reported,
    because a run's clearance is only as safe as its lowest ink.
    """
    try:
        from PIL import Image
    except ImportError as error:  # a missing measurement dependency fails loudly (R-18)
        raise Refusal(
            f"cannot measure colophon clearance: Pillow is not importable ({error})"
        ) from error
    paper = _luma(_parse_rgb(page.evaluate(PAPER_JS)))
    band = page.eval_on_selector(".colophon", "el => el.getBoundingClientRect().height")
    strip_rows = round(float(band) * CLEARANCE_SCALE)
    sheets = page.locator(".sheet")
    worst: float | None = None
    for index in range(sheets.count()):
        with Image.open(io.BytesIO(sheets.nth(index).screenshot())) as opened:
            raster = opened.convert("RGB")
        width, height = raster.size
        pixels = raster.load()
        if pixels is None:  # pragma: no cover - a loaded image always exposes its pixels
            raise Refusal("cannot measure colophon clearance: the page raster is unreadable")
        lowest = None
        for y in range(height - 1, height - strip_rows - 1, -1):
            for x in range(width):
                if abs(_luma(pixels[x, y]) - paper) > CLEARANCE_LUMA_THRESHOLD:
                    lowest = y
                    break
            if lowest is not None:
                break
        if lowest is None:
            raise Refusal("cannot measure colophon clearance: no painted ink in the colophon band")
        clearance = (height - lowest - 1) / CLEARANCE_SCALE / PX_PER_IN
        worst = clearance if worst is None else min(worst, clearance)
    if worst is None:  # pragma: no cover - a printed deck always has a sheet
        raise Refusal("cannot measure colophon clearance: the document has no page")
    return round(worst, 4)


def open_document(page: Any, path: Path) -> None:
    """Load the written HTML from ``file://`` at print media with its faces settled."""
    page.goto(path.as_uri(), wait_until="load")
    page.emulate_media(media="print")
    page.evaluate("async () => { await document.fonts.ready; }")


# --------------------------------------------------------------------------- #
# The report (§5.6, R-09)
# --------------------------------------------------------------------------- #


def font_digests() -> dict[str, str]:
    """Return the sha256 of each bundled face, so an overflow number is auditable."""
    return {
        key: hashlib.sha256((FONT_DIR / relative).read_bytes()).hexdigest()
        for key, _, _, _, relative in FACES
    }


def card_entry(
    card: Mapping[str, Any], index: int, layout: Layout, overflow: int, budget: int
) -> dict[str, Any]:
    """Build one card's report entry, in deck order, with its back position (§5.6).

    ``split_violations`` is the linter's own answer for the card — ``split_rule`` with this
    deck's budget — so the report names the rule that gated the card, and its absence is the
    proof the gate ran.
    """
    sheet, slot = divmod(index, layout.cards_per_page)
    row, column = divmod(slot, layout.columns)
    return {
        "n": card.get("n"),
        "sheet": sheet + 1,
        "row": row,
        "col": column,
        "back_row": row,
        "back_col": layout.columns - 1 - column,
        "overflow_px": overflow,
        "definition_chars": len(str(card.get("definition", ""))),
        "example_chars": len(str(card.get("example_sentence", ""))),
        "split_violations": lint_module().split_rule(dict(card), budget),
    }


def build_report(
    *,
    deck_path: Path,
    deck: Mapping[str, Any],
    layout: Layout,
    sheets: int,
    executable: Path,
    build: int | None,
    entries: Sequence[dict[str, Any]],
    colophon_overflow: int,
    colophon_clearance: float,
    split: Mapping[str, Any],
) -> dict[str, Any]:
    """Build the fit report: deterministic, sorted, and carrying no timestamp (R-09)."""
    pages = sheets * 2
    seen = [entry["n"] for entry in entries]
    every_card_once = len(seen) == len(set(seen)) == len(layout_cards(deck))
    passed = (
        all(entry["overflow_px"] == 0 for entry in entries)
        and colophon_overflow == 0
        and colophon_clearance >= COLOPHON_CLEARANCE_FLOOR_IN
        and pages % 2 == 0
        and every_card_once
        and all(not entry["split_violations"] for entry in entries)
    )
    return {
        "schema": FIT_SCHEMA,
        "deck": str(deck_path),
        "page_size": layout.page_size,
        "grid": layout.grid,
        "cards_per_page": layout.cards_per_page,
        "type_scale": layout.type_scale,
        "theme": layout.theme,
        "sheets": sheets,
        "pages": pages,
        "browser": str(executable),
        "browser_version": browser_version(executable, build),
        "fonts": font_digests(),
        "split": dict(split),
        "cards": list(entries),
        "max_overflow_px": max((entry["overflow_px"] for entry in entries), default=0),
        "colophon_overflow_px": colophon_overflow,
        "colophon_clearance_in": colophon_clearance,
        "colophon_clearance_floor_in": COLOPHON_CLEARANCE_FLOOR_IN,
        "pass": passed,
    }


def layout_cards(deck: Mapping[str, Any]) -> list[Any]:
    """Return the deck's cards as the report counts them."""
    cards = deck.get("cards")
    return cards if isinstance(cards, list) else []


def write_report(path: Path, report: Mapping[str, Any]) -> None:
    """Write the report with sorted keys and a trailing newline, and no timestamp."""
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- #
# The two runs: print and preview (§5.8, §5.10)
# --------------------------------------------------------------------------- #


def playwright_factory() -> Any:
    """Import Playwright lazily, so the pure geometry imports without a browser stack."""
    from playwright.sync_api import sync_playwright

    return sync_playwright()


def run_print(
    *,
    deck_path: Path,
    deck: Mapping[str, Any],
    cards: Sequence[Mapping[str, Any]],
    layout: Layout,
    out_dir: Path,
    executable: Path,
    build: int | None,
    html_path: Path,
    split: Mapping[str, Any],
) -> int:
    """Measure the written document, print the duplex PDF and write the fit report."""
    sheets = sheet_count(len(cards), layout.cards_per_page)
    manager = playwright_factory()
    with manager as playwright:
        browser = playwright.chromium.launch(executable_path=str(executable))
        try:
            # R-18: the clearance reading needs a device-scale-4 raster, so the print
            # page is opened at that scale; the PDF is vector and unaffected by it.
            context = browser.new_context(
                device_scale_factor=CLEARANCE_SCALE,
                viewport={
                    "width": round(layout.page.width_px),
                    "height": round(layout.page.height_px),
                },
            )
            page = context.new_page()
            open_document(page, html_path)
            check_fonts(page)
            measured = measure_back_cells(page)
            colophon_overflow = measure_colophon(page)
            colophon_clearance = measure_colophon_clearance(page)
            pdf_path = out_dir / f"{deck_path.stem}.pdf"
            page.pdf(
                path=str(pdf_path),
                prefer_css_page_size=True,
                print_background=True,
            )
        finally:
            browser.close()
    entries = [
        card_entry(card, index, layout, measured.get(str(card.get("n")), 0), split["budget_chars"])
        for index, card in enumerate(cards)
    ]
    report = build_report(
        deck_path=deck_path,
        deck=deck,
        layout=layout,
        sheets=sheets,
        executable=executable,
        build=build,
        entries=entries,
        colophon_overflow=colophon_overflow,
        colophon_clearance=colophon_clearance,
        split=split,
    )
    write_report(out_dir / "fit_report.json", report)
    print(
        f"{PROG}: wrote {pdf_path.name}, {html_path.name}, fit_report.json; "
        f"pass={str(report['pass']).lower()} "
        f"max_overflow_px={report['max_overflow_px']} "
        f"colophon_overflow_px={report['colophon_overflow_px']} "
        f"colophon_clearance_in={report['colophon_clearance_in']}"
    )
    if report["colophon_clearance_in"] < COLOPHON_CLEARANCE_FLOOR_IN:
        print(
            f"{PROG}: colophon clearance {report['colophon_clearance_in']:.4f}in is below "
            f"the {COLOPHON_CLEARANCE_FLOOR_IN:.2f}in floor (painted ink)",
            file=sys.stderr,
        )
    return 0 if report["pass"] else 1


def run_preview(
    *,
    card: Mapping[str, Any],
    index: int,
    deck: Mapping[str, Any],
    cards: Sequence[Mapping[str, Any]],
    layout: Layout,
    out_dir: Path,
    executable: Path,
    html_path: Path,
    split: Mapping[str, Any],
) -> int:
    """Render one card at its print cell into a PNG; exit 0 even when it overflows (R-12)."""
    manager = playwright_factory()
    with manager as playwright:
        browser = playwright.chromium.launch(executable_path=str(executable))
        try:
            context = browser.new_context(
                device_scale_factor=2,
                viewport={
                    "width": round(layout.page.width_px),
                    "height": round(layout.page.height_px),
                },
            )
            page = context.new_page()
            open_document(page, html_path)
            check_fonts(page)
            measured = measure_back_cells(page)
            png_path = out_dir / f"preview-card-{card.get('n')}.png"
            page.screenshot(path=str(png_path), full_page=False)
            context.close()
        finally:
            browser.close()
    entry = card_entry(
        card, index, layout, measured.get(str(card.get("n")), 0), split["budget_chars"]
    )
    print(json.dumps(entry, sort_keys=True))
    print(
        f"{PROG}: wrote {png_path.name}; overflow_px={entry['overflow_px']} "
        "(a preview is the diagnostic path, not the gate)"
    )
    return 0


# --------------------------------------------------------------------------- #
# The CLI (§5.6, §5.8)
# --------------------------------------------------------------------------- #


def parse_args(argv: Sequence[str] | None) -> SimpleNamespace:
    """Parse the one documented CLI: a deck, an output directory, and two options."""
    parser = argparse.ArgumentParser(
        prog=PROG,
        description=(
            "Render an approved VocabCard deck to a duplex-printable sheet: the PDF, a "
            "self-contained HTML and a fit report that gates the print."
        ),
    )
    parser.add_argument("deck", type=Path, help="the deck.yaml to render")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    parser.add_argument(
        "--preview", type=int, metavar="N", help="render card n as a PNG at its print cell"
    )
    parser.add_argument(
        "--chromium", metavar="PATH", help="the Chromium executable; never downloaded"
    )
    return parser.parse_args(argv)


def render(args: SimpleNamespace, environ: Mapping[str, str]) -> int:
    """Drive one run: load, refuse, write the HTML, print or preview, report."""
    deck_path: Path = args.deck
    out_dir: Path = args.out
    deck = load_deck(deck_path)
    cards = require_cards(deck)
    layout = read_layout(deck)
    # The text-budget gate, before anything is written: an unmeasured pair is a refusal here
    # (§5.4, R-06), and every deck that is rendered carries the rule's number.
    split = split_block(layout)
    previewing = args.preview is not None
    if not previewing:
        require_approved(cards)

    if previewing:
        numbers = [int(card["n"]) for card in cards]
        if args.preview not in numbers:
            raise Refusal(
                f"--preview {args.preview} is outside the deck's card numbers "
                f"{min(numbers)}–{max(numbers)}"
            )
        index = numbers.index(args.preview)
        document = build_preview_document(cards[index], index, deck, cards, layout)
    else:
        document = build_print_document(deck, cards, layout)

    document, _ = absolutise_font_srcs(document, FONT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / f"{deck_path.stem}.html"
    html_path.write_text(document, encoding="utf-8")

    if layout.theme == "dark" and not previewing:
        raise Refusal(DARK_REFUSAL, exit_code=2)

    executable, build = resolve_browser(args.chromium, environ)

    if previewing:
        return run_preview(
            card=cards[index],
            index=index,
            deck=deck,
            cards=cards,
            layout=layout,
            out_dir=out_dir,
            executable=executable,
            html_path=html_path,
            split=split,
        )
    return run_print(
        deck_path=deck_path,
        deck=deck,
        cards=cards,
        layout=layout,
        out_dir=out_dir,
        executable=executable,
        build=build,
        html_path=html_path,
        split=split,
    )


def main(argv: Sequence[str] | None = None, environ: Mapping[str, str] | None = None) -> int:
    """Run the CLI and turn every refusal into one stderr line and its exit code."""
    args = parse_args(argv)
    try:
        return render(args, os.environ if environ is None else environ)
    except Refusal as refusal:
        print(f"{PROG}: {refusal.message}", file=sys.stderr)
        return refusal.exit_code


if __name__ == "__main__":
    sys.exit(main())
