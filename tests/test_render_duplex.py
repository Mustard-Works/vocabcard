"""Contract tests for the v0.4.0 duplex sheet: the templates (slice 01) and the renderer (slice 02).

Part one fills ``templates/card_sheet.html`` and ``templates/styles.css`` directly and
never imports ``render_duplex.py``; every case name there contains ``template``. Part two
drives ``scripts/render_duplex.py`` as a process, or imports its pure geometry and browser
resolver by path, and covers cases 1-15 of mission §5.11 plus case 17 (the capacity table,
added by slice ``03``) and case 16, the split rule, written by v0.6.0's slice 1 once the
owner's shape decision and the four-word definition minimum were in: the renderer's
``split_violations`` come from ``lint.split_rule``, the report's ``split`` block carries
the rule's own units, and a deck on an unmeasured layout is refused rather than rendered
untested.

Every case builds its deck inline in ``tmp_path``; no fixture deck is read. Browser-backed
cases resolve the cached Chromium and fail rather than skip when it is missing (R-15),
unless ``VOCABCARD_ALLOW_NO_BROWSER=1`` is set; the skip report names each skipped case.
"""

from __future__ import annotations

import ast
import html
import importlib.util
import json
import os
import re
import shutil
import string
import subprocess
import sys
from collections.abc import Iterator, Sequence
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
from PIL import Image
from playwright.sync_api import Browser, Page, sync_playwright
from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "vocabcard" / "skills" / "vocab-core"
TEMPLATES = PLUGIN / "templates"
FONTS = PLUGIN / "fonts"
CARD_SHEET = TEMPLATES / "card_sheet.html"
STYLESHEET = TEMPLATES / "styles.css"

PX_PER_IN = 96.0
PAGE_W_PX = 8.5 * PX_PER_IN  # 816
PAGE_H_PX = 11.0 * PX_PER_IN  # 1056
BAND_H_PX = 0.44 * PX_PER_IN  # 42.24
CARD_AREA_PX = PAGE_H_PX - BAND_H_PX  # 1013.76
CELL_W_PX = PAGE_W_PX / 2  # 408
CELL_H_PX = CARD_AREA_PX / 2  # 506.88

PLACEHOLDERS = {
    "theme_class",
    "scale_class",
    "cells",
    "cut_h_lines",
    "colophon_left",
    "colophon_right",
    "font_base",
}

# The mockup's k-2 2x2 sample (docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.html).
WORDS = ["plant", "river", "garden", "friend"]

PLANT_DEF = "A living thing that grows in soil or water and makes its own food from sunlight."
PLANT_EX = "The plant in the window needs water every day."
RIVER_DEF = (
    "A long, moving path of water that flows across the land and empties into a lake or the sea."
)
RIVER_EX = "We walked along the river and counted the boats."
GARDEN_DEF = "A piece of ground where people grow flowers, vegetables, or other plants."
GARDEN_EX = "Our garden is full of red flowers in summer."
LONG_DEF = (
    "A person whom one knows well and with whom one shares a bond of mutual affection that is "
    "not usually a bond of family or sexual love, and whose company one seeks and enjoys, and "
    "to whose wellbeing one gives thought, and on whom one can rely in times of difficulty, and "
    "with whom one shares interests, activities, or experiences over a period of time, whether "
    "met at school, at work, in a place of worship, or in the ordinary course of a life lived "
    "among other people, and whose greeting one returns with gladness."
)
LONG_EX = "My friend and I share our lunch at school."

# The worst-case colophon the proof contract measures: a long deck title plus the
# whole mandated credit set (US5, R-02, R-04, R-05).
LONG_TITLE = "Rainforest Animals: A Two-Week Reading Unit"
COLOPHON_LEFT = f"<b>VOCABCARD</b> · {LONG_TITLE} · k-2 · Weeks 1–2 · 12 cards"
COLOPHON_RIGHT = (
    "CC BY-SA 4.0 — https://creativecommons.org/licenses/by-sa/4.0/ · "
    "definitions: Wiktionary contributors via kaikki.org · "
    "examples: Open English WordNet 2026 (Princeton), Tatoeba CC0 1.0"
)
MANDATED_STRINGS = [
    "VOCABCARD",
    LONG_TITLE,
    "Weeks 1–2",
    "https://creativecommons.org/licenses/by-sa/4.0/",
    "Wiktionary contributors via kaikki.org",
    "Open English WordNet 2026 (Princeton)",
    "Tatoeba CC0 1.0",
]


def _cached_chromium() -> Path | None:
    """Return the cached Chromium executable, ordered by integer build (R-13).

    ``chromium_headless_shell-*`` wins a tie with ``chromium-*`` and a build number is
    compared as an integer, so ``chromium-999`` never outranks ``chromium-1223``.
    """
    cache = Path(
        os.environ.get(
            "PLAYWRIGHT_BROWSERS_PATH",
            str(Path.home() / "Library" / "Caches" / "ms-playwright"),
        )
    )
    found: list[tuple[int, int, Path]] = []
    for entry in cache.glob("chromium*"):
        match = re.fullmatch(r"(chromium_headless_shell|chromium)-(\d+)", entry.name)
        if match is None:
            continue
        shell = match.group(1) == "chromium_headless_shell"
        if shell:
            executable = next(entry.glob("*/chrome-headless-shell"), None)
        else:
            executable = next(entry.glob("*/Chromium.app/Contents/MacOS/Chromium"), None)
        if executable is not None and executable.is_file():
            found.append((int(match.group(2)), 1 if shell else 0, executable))
    if not found:
        return None
    found.sort()
    return found[-1][2]


@pytest.fixture(scope="module")
def browser() -> Iterator[Browser]:
    """Launch the cached Chromium; fail rather than skip when it is missing (R-15)."""
    executable = _cached_chromium()
    if executable is None:
        if os.environ.get("VOCABCARD_ALLOW_NO_BROWSER") == "1":
            pytest.skip("no cached Chromium under the Playwright browser cache")
        pytest.fail(
            "no cached Chromium under the Playwright browser cache; set "
            "VOCABCARD_ALLOW_NO_BROWSER=1 to skip the browser-backed template cases"
        )
    with sync_playwright() as playwright:
        instance = playwright.chromium.launch(executable_path=str(executable))
        try:
            yield instance
        finally:
            instance.close()


def _document(
    body: str,
    *,
    theme: str = "theme-color",
    scale: str = "scale-extra-large",
    extra_css: str = "",
    page_size: str = "8.5in 11in",
) -> str:
    """Wrap a filled sheet fragment in the renderer's document skeleton."""
    stylesheet = STYLESHEET.read_text(encoding="utf-8")
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        f"<style>@page {{ size: {page_size}; margin: 0; }}</style>\n"
        f"<style>\n{stylesheet}\n</style>\n"
        f"<style>{extra_css}</style>\n"
        "</head>\n"
        f'<body class="{theme} {scale}">\n'
        f"{body}\n"
        "</body>\n"
        "</html>\n"
    )


def _fill(
    *,
    theme: str = "color",
    scale: str = "extra-large",
    cells: str = "",
    cut_h_lines: str = "",
    colophon_left: str = "",
    colophon_right: str = "",
    font_base: Path = FONTS,
) -> str:
    """Substitute the fragment's seven placeholders with one page's content."""
    template = string.Template(CARD_SHEET.read_text(encoding="utf-8"))
    return template.substitute(
        theme_class=f"theme-{theme}",
        scale_class=f"scale-{scale}",
        cells=cells,
        cut_h_lines=cut_h_lines,
        colophon_left=colophon_left,
        colophon_right=colophon_right,
        font_base=font_base.as_uri(),
    )


def _front_cells(words: list[str]) -> str:
    """Render the word-only cells of a front page."""
    return "".join(
        f'<div class="cell front-cell"><span class="word">{html.escape(word)}</span></div>'
        for word in words
    )


def _back_cells(pairs: list[tuple[str, str]]) -> str:
    """Render the definition-and-example cells of a back page."""
    return "".join(
        '<div class="cell back-cell">'
        f'<p class="def">{html.escape(definition)}</p>'
        f'<p class="ex">{html.escape(example)}</p>'
        "</div>"
        for definition, example in pairs
    )


def _cut_h_lines(rows: int) -> str:
    """Render N−1 interior row cut lines at y = k·H/N, as the renderer does."""
    return "\n".join(
        f'    <div class="cut-h" style="top: calc((100% - var(--band-h)) * {k} / {rows})"></div>'
        for k in range(1, rows)
    )


def _open(page: Page, path: Path, document: str) -> None:
    """Write the document, load it from ``file://``, and settle print media and fonts."""
    path.write_text(document, encoding="utf-8")
    page.goto(path.as_uri(), wait_until="load")
    page.emulate_media(media="print")
    page.evaluate("async () => { await document.fonts.ready; }")


def _rect(page: Page, selector: str) -> dict[str, float]:
    """Return the border-box rectangle of the first match."""
    return page.eval_on_selector(
        selector,
        """el => {
            const r = el.getBoundingClientRect();
            return {top: r.top, left: r.left, right: r.right, bottom: r.bottom,
                    width: r.width, height: r.height};
        }""",
    )


def _overflow_px(page: Page, selector: str) -> int:
    """Measure a box's content against its content box, as the fit gate does."""
    return page.eval_on_selector(
        selector,
        """el => Math.ceil(Math.max(0,
            el.scrollHeight - el.clientHeight,
            el.scrollWidth - el.clientWidth))""",
    )


def _computed(page: Page, selector: str, properties: list[str]) -> dict[str, str]:
    """Read computed style properties of the first match."""
    return page.eval_on_selector(
        selector,
        """(el, properties) => {
            const style = getComputedStyle(el);
            const out = {};
            for (const property of properties) out[property] = style.getPropertyValue(property);
            return out;
        }""",
        properties,
    )


def _text_lines(page: Page, selector: str) -> int:
    """Count the line boxes the element's text occupies."""
    return page.eval_on_selector(
        selector,
        """el => {
            const range = document.createRange();
            range.selectNodeContents(el);
            const tops = new Set();
            for (const r of range.getClientRects()) {
                if (r.width > 0 && r.height > 0) tops.add(Math.round(r.top * 100) / 100);
            }
            return tops.size;
        }""",
    )


def _faces(page: Page) -> list[dict[str, str]]:
    """Return every declared face's family, weight, style and status."""
    return page.evaluate(
        """() => [...document.fonts].map(font => ({
            family: font.family,
            weight: font.weight,
            style: font.style,
            status: font.status,
        }))"""
    )


def _sample_back() -> str:
    """The mockup's k-2 back page in mirrored cell order (river, plant, friend, garden)."""
    return _back_cells(
        [
            (RIVER_DEF, RIVER_EX),
            (PLANT_DEF, PLANT_EX),
            (LONG_DEF, LONG_EX),
            (GARDEN_DEF, GARDEN_EX),
        ]
    )


# --------------------------------------------------------------------------- #
# The template's structure
# --------------------------------------------------------------------------- #


# Case 1: the fragment is a seven-placeholder sheet with no logic.
def test_template_has_exactly_seven_placeholders_and_no_logic() -> None:
    """The fragment declares the seven placeholders, one section and four OFL faces."""
    source = CARD_SHEET.read_text(encoding="utf-8")
    assert set(string.Template(source).get_identifiers()) == PLACEHOLDERS
    assert source.count("<section") == 1
    assert source.count("</section>") == 1
    assert "<script" not in source.lower()
    assert "${" not in source
    assert "http://" not in source
    assert "https://" not in source

    faces = re.findall(r"@font-face\s*\{(.*?)\}", source, re.S)
    assert len(faces) == 4
    declared = set()
    for block in faces:
        family = re.search(r'font-family:\s*"([^"]+)"', block)
        weight = re.search(r"font-weight:\s*([^;]+);", block)
        style = re.search(r"font-style:\s*([^;]+);", block)
        assert family is not None and weight is not None and style is not None
        declared.add((family.group(1), weight.group(1).strip(), style.group(1).strip()))
        assert "font-display: block" in block
        assert 'url("$font_base/' in block
    assert declared == {
        ("Atkinson Hyperlegible", "400", "normal"),
        ("Atkinson Hyperlegible", "700", "normal"),
        ("Source Serif 4", "200 900", "normal"),
        ("Source Serif 4", "200 900", "italic"),
    }
    assert "http://" not in STYLESHEET.read_text(encoding="utf-8")
    assert "https://" not in STYLESHEET.read_text(encoding="utf-8")


# --------------------------------------------------------------------------- #
# Geometry and the cut lines
# --------------------------------------------------------------------------- #


# Case 2: Letter 2x2 page and cell geometry.
def test_template_letter_page_and_cell_geometry(browser: Browser, tmp_path: Path) -> None:
    """A Letter 2x2 sheet is 816x1056 px, its cell 4.25x5.28 in with 0.18 in padding."""
    page = browser.new_page()
    try:
        document = _document(
            _fill(
                cells=_front_cells(WORDS),
                cut_h_lines=_cut_h_lines(2),
                colophon_left=COLOPHON_LEFT,
                colophon_right=COLOPHON_RIGHT,
            )
        )
        _open(page, tmp_path / "letter.html", document)
        sheet = _rect(page, ".sheet")
        cell = _rect(page, ".cell")
        padding = _computed(
            page, ".cell", ["padding-top", "padding-right", "padding-bottom", "padding-left"]
        )
        assert sheet["width"] == pytest.approx(PAGE_W_PX, abs=0.01)
        assert sheet["height"] == pytest.approx(PAGE_H_PX, abs=0.01)
        assert cell["width"] == pytest.approx(CELL_W_PX, abs=0.01)
        assert cell["height"] == pytest.approx(CELL_H_PX, abs=0.01)
        assert [float(value.removesuffix("px")) for value in padding.values()] == pytest.approx(
            [0.18 * PX_PER_IN] * 4, abs=0.01
        )
        assert sheet["top"] == pytest.approx(0, abs=0.01)
        print(
            "template_letter_geometry:",
            f"sheet={sheet['width']:.2f}x{sheet['height']:.2f}px",
            f"cell={cell['width']:.2f}x{cell['height']:.2f}px",
            f"padding={list(padding.values())}",
        )
    finally:
        page.close()


# Case 3: N rows carry N−1 interior cut lines at y = k·H/N.
def test_template_cut_lines_match_the_row_count(browser: Browser, tmp_path: Path) -> None:
    """Every 2xN sample draws N−1 row cuts at k·H/N, from one at 2x2 to five at 2x6."""
    page = browser.new_page()
    try:
        pool = WORDS + ["window", "stone", "water", "light"]
        counts: dict[int, int] = {}
        for rows in (2, 3, 4, 5, 6):
            document = _document(
                _fill(
                    cells=_front_cells([pool[index % len(pool)] for index in range(rows * 2)]),
                    cut_h_lines=_cut_h_lines(rows),
                    colophon_left=COLOPHON_LEFT,
                    colophon_right=COLOPHON_RIGHT,
                ),
                extra_css=f":root {{ --rows: {rows}; }}",
            )
            _open(page, tmp_path / f"rows-{rows}.html", document)
            tops = page.eval_on_selector_all(
                ".cut-h", "els => els.map(el => el.getBoundingClientRect().top)"
            )
            assert len(tops) == rows - 1, f"{rows} rows should draw {rows - 1} cuts"
            expected = [k * CARD_AREA_PX / rows for k in range(1, rows)]
            assert tops == pytest.approx(expected, abs=0.05)
            counts[rows] = len(tops)
        print("template_cut_lines: cut-h per 2xN =", counts)
    finally:
        page.close()


# --------------------------------------------------------------------------- #
# The colophon: two fixed zones, wrapping, and never an ellipsis
# --------------------------------------------------------------------------- #


# Case 4: the identification is reserved and the credit set wraps inside the band.
def test_template_colophon_wraps_inside_the_band(browser: Browser, tmp_path: Path) -> None:
    """The worst case wraps to a second line, fits the band, and never truncates the left."""
    page = browser.new_page()
    try:
        document = _document(
            _fill(
                cells=_sample_back(),
                cut_h_lines=_cut_h_lines(2),
                colophon_left=COLOPHON_LEFT,
                colophon_right=COLOPHON_RIGHT,
            ),
            extra_css=":root { --colophon-lh: 1.0; }",
        )
        _open(page, tmp_path / "worst-colophon.html", document)

        band = _rect(page, ".colophon")
        assert band["height"] == pytest.approx(BAND_H_PX, abs=0.01)
        assert band["top"] == pytest.approx(CARD_AREA_PX, abs=0.01)
        assert _overflow_px(page, ".colophon") == 0

        left = page.eval_on_selector(
            ".colophon .left",
            "el => ({scrollWidth: el.scrollWidth, clientWidth: el.clientWidth, "
            "text: el.textContent})",
        )
        assert left["scrollWidth"] == left["clientWidth"], "the identification zone truncates"
        assert left["text"] == (f"VOCABCARD · {LONG_TITLE} · k-2 · Weeks 1–2 · 12 cards")

        left_style = _computed(
            page,
            ".colophon .left",
            ["white-space", "text-overflow", "overflow-x", "flex-grow", "flex-shrink"],
        )
        assert left_style == {
            "white-space": "nowrap",
            "text-overflow": "clip",
            "overflow-x": "visible",
            "flex-grow": "0",
            "flex-shrink": "0",
        }

        right_style = _computed(
            page, ".colophon .right", ["white-space", "text-overflow", "overflow-x", "min-width"]
        )
        assert right_style["white-space"] == "normal"
        assert right_style["text-overflow"] == "clip"
        assert right_style["overflow-x"] == "visible"
        assert right_style["min-width"] == "0px"

        lines = _text_lines(page, ".colophon .right")
        right = _rect(page, ".colophon .right")
        clearance = PAGE_H_PX - right["bottom"]
        assert lines >= 2, "the credit set must wrap, not sit on one line"
        assert clearance >= 0.25 * PX_PER_IN, "the band's text runs into the unprintable margin"
        assert COLOPHON_RIGHT in page.inner_text(".colophon .right")
        print(
            "template_colophon_wrap:",
            f"overflow_px={_overflow_px(page, '.colophon')}",
            f"left_scrollWidth={left['scrollWidth']} left_clientWidth={left['clientWidth']}",
            f"right_lines={lines}",
            f"text_clearance={clearance:.2f}px ({clearance / PX_PER_IN:.3f}in)",
            f"right_width={right['width']:.2f}px",
        )
    finally:
        page.close()


# Case 5: the printed PDF carries every mandated colophon string.
def test_template_colophon_prints_every_mandated_string(browser: Browser, tmp_path: Path) -> None:
    """Pdftotext of the worst-case sheet prints the title, week, URL and every credit."""
    pdftotext = shutil.which("pdftotext")
    if pdftotext is None:
        pytest.fail("pdftotext is required by the slice's proof contract and was not found")
    page = browser.new_page()
    try:
        document = _document(
            _fill(
                cells=_sample_back(),
                cut_h_lines=_cut_h_lines(2),
                colophon_left=COLOPHON_LEFT,
                colophon_right=COLOPHON_RIGHT,
            ),
            extra_css=":root { --colophon-lh: 1.0; }",
        )
        path = tmp_path / "worst-colophon.html"
        _open(page, path, document)
        pdf = tmp_path / "worst-colophon.pdf"
        page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        result = subprocess.run(
            [pdftotext, str(pdf), "-"], capture_output=True, text=True, check=False
        )
        assert result.returncode == 0, result.stderr
        extracted = result.stdout
        for needle in MANDATED_STRINGS:
            assert needle in extracted, f"pdftotext lost {needle!r}"
        print("template_colophon_pdftotext:\n" + extracted.strip())
    finally:
        page.close()


# --------------------------------------------------------------------------- #
# The four faces, the themes and the scales
# --------------------------------------------------------------------------- #


# Case 6: the fixed k-2 2x2 Letter sample, both pages.
def test_template_mockup_sample_renders_both_pages(browser: Browser, tmp_path: Path) -> None:
    """The sample fills two Letter sheets: four words on the front, the long card on the back."""
    page = browser.new_page()
    try:
        colophon = {
            "colophon_left": COLOPHON_LEFT,
            "colophon_right": COLOPHON_RIGHT,
        }
        front = _fill(cells=_front_cells(WORDS), cut_h_lines=_cut_h_lines(2), **colophon)
        back = _fill(cells=_sample_back(), cut_h_lines=_cut_h_lines(2), **colophon)
        _open(page, tmp_path / "sample.html", _document(front + back))

        sheets = page.eval_on_selector_all(
            ".sheet",
            "els => els.map(el => { const r = el.getBoundingClientRect(); "
            "return {width: r.width, height: r.height}; })",
        )
        assert len(sheets) == 2
        for sheet in sheets:
            assert sheet["width"] == pytest.approx(PAGE_W_PX, abs=0.01)
            assert sheet["height"] == pytest.approx(PAGE_H_PX, abs=0.01)
        assert (
            page.eval_on_selector_all(
                ".sheet:first-of-type .word", "els => els.map(el => el.textContent)"
            )
            == WORDS
        )
        back_text = page.eval_on_selector_all(
            ".sheet:last-of-type .def", "els => els.map(el => el.textContent)"
        )
        assert back_text[0] == RIVER_DEF
        assert LONG_DEF in back_text
        print(
            "template_sample:",
            f"sheets={len(sheets)}",
            f"front_words={WORDS}",
            "back_order=river, plant, friend, garden",
        )
    finally:
        page.close()


# Case 7: all four bundled faces load from the file:// base.
def test_template_four_faces_load_from_the_file_base(browser: Browser, tmp_path: Path) -> None:
    """Atkinson 400/700 and Source Serif 4 roman/italic each report loaded."""
    page = browser.new_page()
    try:
        document = _document(
            _fill(
                cells=_front_cells(WORDS) + _sample_back(),
                cut_h_lines=_cut_h_lines(4),
                colophon_left=COLOPHON_LEFT,
                colophon_right=COLOPHON_RIGHT,
            ),
            extra_css=":root { --rows: 4; }",
        )
        _open(page, tmp_path / "faces.html", document)
        faces = _faces(page)
        statuses = {
            (face["family"], face["weight"], face["style"]): face["status"] for face in faces
        }
        assert statuses == {
            ("Atkinson Hyperlegible", "400", "normal"): "loaded",
            ("Atkinson Hyperlegible", "700", "normal"): "loaded",
            ("Source Serif 4", "200 900", "normal"): "loaded",
            ("Source Serif 4", "200 900", "italic"): "loaded",
        }
        word_family = _computed(page, ".word", ["font-family"])["font-family"]
        definition_family = _computed(page, ".def", ["font-family"])["font-family"]
        example_style = _computed(page, ".ex", ["font-style"])["font-style"]
        assert "Atkinson Hyperlegible" in word_family
        assert "Source Serif 4" in definition_family
        assert example_style == "italic"
        print("template_fonts:", statuses)
    finally:
        page.close()


# Case 7: three themes and five scales set different computed tokens.
def test_template_themes_and_scales_differ(browser: Browser, tmp_path: Path) -> None:
    """theme-color/mono/dark and the five scales each set their §5.5 tokens."""
    page = browser.new_page()
    try:
        palettes: dict[str, dict[str, str]] = {}
        for theme in ("color", "mono", "dark"):
            document = _document(
                _fill(theme=theme, cells="", cut_h_lines=""),
                theme=f"theme-{theme}",
            )
            _open(page, tmp_path / f"theme-{theme}.html", document)
            palettes[theme] = _computed(
                page, "body", ["--paper", "--ink", "--muted", "--cut", "--accent"]
            )
        assert len({tuple(sorted(palette.items())) for palette in palettes.values()}) == 3
        assert palettes["color"]["--paper"].lower() == "#fffdf7"
        assert palettes["color"]["--accent"].lower() == "#24604f"
        assert palettes["mono"]["--paper"].lower() == "#ffffff"
        assert palettes["mono"]["--accent"].lower() == "#000000"
        assert palettes["dark"]["--paper"].lower() == "#121212"

        sizes: dict[str, dict[str, str]] = {}
        for scale in (
            "extra-large",
            "large",
            "standard",
            "compact-medium",
            "compact",
        ):
            document = _document(
                _fill(scale=scale, cells="", cut_h_lines=""), scale=f"scale-{scale}"
            )
            _open(page, tmp_path / f"scale-{scale}.html", document)
            sizes[scale] = _computed(page, "body", ["--word-size", "--def-size", "--ex-size"])
        assert [sizes[scale]["--word-size"] for scale in sizes] == [
            "64pt",
            "52pt",
            "44pt",
            "36pt",
            "30pt",
        ]
        assert len({values["--word-size"] for values in sizes.values()}) == 5
        assert len({values["--def-size"] for values in sizes.values()}) == 5
        assert len({values["--ex-size"] for values in sizes.values()}) == 5
        print("template_themes:", palettes)
        print("template_scales:", sizes)
    finally:
        page.close()


# --------------------------------------------------------------------------- #
# The band's top edge
# --------------------------------------------------------------------------- #


# Case 8: the band's top edge carries one dashed stroke and no solid border.
def test_template_band_top_edge_carries_one_dashed_stroke(browser: Browser, tmp_path: Path) -> None:
    """The dashed .cut-band is the only stroke at the band's top; .colophon adds none."""
    page = browser.new_page()
    try:
        document = _document(
            _fill(
                cells=_front_cells(WORDS),
                cut_h_lines=_cut_h_lines(2),
                colophon_left=COLOPHON_LEFT,
                colophon_right=COLOPHON_RIGHT,
            )
        )
        _open(page, tmp_path / "band-stroke.html", document)

        band = _rect(page, ".cut-band")
        assert band["bottom"] == pytest.approx(CARD_AREA_PX, abs=0.01)
        stroke = _computed(
            page,
            ".cut-band",
            ["border-top-style", "border-top-width", "border-top-color"],
        )
        assert stroke["border-top-style"] == "dashed"
        assert stroke["border-top-width"] == "1px"
        assert stroke["border-top-color"] == "rgb(185, 177, 166)"

        colophon = _computed(page, ".colophon", ["border-top-style", "border-top-width"])
        assert colophon["border-top-width"] == "0px"
        assert colophon["border-top-style"] == "none"

        strokes = page.evaluate(
            """bandTop => [...document.querySelectorAll('*')]
                .filter(el => {
                    const style = getComputedStyle(el);
                    const width = parseFloat(style.borderTopWidth);
                    if (style.borderTopStyle === 'none' || !(width > 0)) return false;
                    const rect = el.getBoundingClientRect();
                    return Math.abs(rect.top - bandTop) <= 1;
                })
                .map(el => el.className)""",
            CARD_AREA_PX,
        )
        assert strokes == ["cut-band"]
        print("template_band_stroke: one stroke at the band top ->", strokes, stroke)
    finally:
        page.close()


RENDERER = PLUGIN / "scripts" / "render_duplex.py"
SCHEMA = PLUGIN / "schemas" / "deck.schema.json"
PX_PER_MM = PX_PER_IN / 25.4
LETTER_PT = (612.0, 792.0)
A4_PT = (595.28, 841.89)
LETTER_PNG = (1632, 2112)

DARK_LINE = (
    'render_duplex.py: deck theme "dark" is screen-only; print themes are color and '
    "mono; use --preview <n> for a dark card"
)

GRIDS: dict[str, tuple[int, int]] = {
    "2x2": (2, 4),
    "2x3": (3, 6),
    "2x4": (4, 8),
    "2x5": (5, 10),
    "2x6": (6, 12),
}

#: The type scale the capacity table measured for each grid. The split gate has a number for
#: those five pairs and no other, so a case that renders every grid must name them (R-06).
MEASURED_SCALE = {
    "2x2": "extra-large",
    "2x3": "large",
    "2x4": "standard",
    "2x5": "compact-medium",
    "2x6": "compact",
}

POOL = [
    "plant",
    "river",
    "garden",
    "friend",
    "window",
    "stone",
    "water",
    "light",
    "harbour",
    "meadow",
    "lantern",
    "pocket",
]

SHORT_DEF = "A short meaning of a word."
SHORT_EX = "A short example sentence."
APPROVED = "a" * 64


# --------------------------------------------------------------------------- #
# Fixtures and helpers
# --------------------------------------------------------------------------- #

_MODULES: dict[str, ModuleType] = {}


def _renderer() -> ModuleType:
    """Import ``render_duplex.py`` by path for its pure functions and constants."""
    if "render_duplex" not in _MODULES:
        spec = importlib.util.spec_from_file_location("render_duplex", RENDERER)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        _MODULES["render_duplex"] = module
    return _MODULES["render_duplex"]


def _browser_or_fail() -> Path:
    """Return the cached Chromium, failing the calling case, never skipping it (R-15).

    The check runs inside the test body rather than in a fixture, so a missing browser
    is reported as a failure of each browser-backed case and not as a setup error or a
    silent skip. ``VOCABCARD_ALLOW_NO_BROWSER=1`` is the documented opt-out.
    """
    try:
        executable, _ = _renderer().resolve_browser(None, os.environ)
    except Exception as refusal:  # noqa: BLE001 - the refusal object is the message
        reason = getattr(refusal, "message", str(refusal))
        if os.environ.get("VOCABCARD_ALLOW_NO_BROWSER") == "1":
            pytest.skip(f"no cached Chromium: {reason}")
        pytest.fail(
            f"no cached Chromium: {reason}; set VOCABCARD_ALLOW_NO_BROWSER=1 to skip the "
            "browser-backed renderer cases"
        )
    return executable


def _provenance(source: str = "wiktionary") -> dict[str, Any]:
    """Return a complete provenance block for one example source."""
    return {
        "definition_source": "Wiktionary via kaikki.org",
        "definition_dump_date": "2026-12-01",
        "definition_url": "https://en.wiktionary.org/wiki/plant",
        "definition_license": "CC-BY-SA-4.0",
        "example_source": source,
        "example_id": None,
        "example_license": "CC-BY-SA-4.0" if source == "wiktionary" else "CC0-1.0",
        "modified": False,
        "modifications": "",
    }


def _card(
    n: int,
    word: str,
    definition: str = SHORT_DEF,
    example: str = SHORT_EX,
    *,
    source: str = "wiktionary",
    week: int = 1,
    approval: str | None = APPROVED,
) -> dict[str, Any]:
    """Return one schema-shaped card."""
    return {
        "n": n,
        "week": week,
        "word": word,
        "part_of_speech": "noun",
        "definition": definition,
        "example_sentence": example,
        "approval_hash": approval,
        "provenance": _provenance(source),
    }


def _cards(count: int, *, definition: str = SHORT_DEF, example: str = SHORT_EX) -> list[Any]:
    """Return ``count`` short cards drawn from the sample words."""
    return [
        _card(index + 1, POOL[index % len(POOL)], definition, example) for index in range(count)
    ]


def _deck(
    cards: Sequence[dict[str, Any]],
    *,
    page_size: str = "letter",
    grid: str = "2x2",
    cards_per_page: int = 4,
    scale: str = "extra-large",
    theme: str = "color",
    title: str = "Backyard Words",
    licence: str = "CC-BY-SA-4.0",
) -> dict[str, Any]:
    """Return a schema-shaped deck around the given cards."""
    return {
        "grade_band": "k-2",
        "title": title,
        "description": "Inline test deck.",
        "print": {
            "page_size": page_size,
            "grid": grid,
            "cards_per_page": cards_per_page,
            "type_scale": scale,
            "theme": theme,
        },
        "source_policy": {
            "primary_wordlist": "seed",
            "license": licence,
            "dictionary_source": "kaikki.org",
            "allow_agent_draft_examples": False,
        },
        "cards": list(cards),
    }


def _write(tmp_path: Path, deck: dict[str, Any], name: str = "deck") -> Path:
    """Write a deck to ``tmp_path`` through the pinned safe YAML dumper."""
    path = tmp_path / f"{name}.yaml"
    yaml = YAML(typ="safe")
    yaml.default_flow_style = False
    with path.open("w", encoding="utf-8") as handle:
        yaml.dump(deck, handle)
    return path


def _run(
    deck: Path,
    out: Path,
    *options: str,
    browser: Path | None = None,
    renderer: Path = RENDERER,
) -> subprocess.CompletedProcess[str]:
    """Run the renderer as a process, with the resolved browser passed explicitly."""
    command = [sys.executable, str(renderer), str(deck), "--out", str(out)]
    if browser is not None:
        command += ["--chromium", str(browser)]
    command += list(options)
    return subprocess.run(command, capture_output=True, text=True, check=False)


def _report(out: Path) -> dict[str, Any]:
    """Return the written fit report."""
    return json.loads((out / "fit_report.json").read_text(encoding="utf-8"))


def _pdf_boxes(path: Path) -> tuple[int, list[tuple[float, float]]]:
    """Return the page count and page sizes of a PDF, without adding a PDF library."""
    raw = path.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", raw))
    boxes = [
        (float(values[2]), float(values[3]))
        for values in (match.split() for match in re.findall(rb"/MediaBox\s*\[([^\]]*)\]", raw))
    ]
    return pages, boxes


def _one_line(result: subprocess.CompletedProcess[str]) -> str:
    """Return stderr when it is exactly one line, failing the test otherwise."""
    lines = [line for line in result.stderr.splitlines() if line.strip()]
    assert len(lines) == 1, f"expected one stderr line, got {result.stderr!r}"
    return lines[0]


def _plugin_copy(tmp_path: Path) -> Path:
    """Copy the plugin into ``tmp_path`` so a font can be removed without touching the repo."""
    target = tmp_path / "plugin"
    for name in ("scripts", "templates", "fonts", "schemas"):
        shutil.copytree(PLUGIN / name, target / name, ignore=shutil.ignore_patterns("__pycache__"))
    return target


def _font_statuses(page: Page) -> dict[tuple[str, str, str], str]:
    """Return every declared face's status, keyed by (family, weight, style)."""
    reported = page.evaluate(
        """async () => {
            const faces = [...document.fonts];
            for (const face of faces) {
                if (face.status !== 'loaded') {
                    try { await face.load(); } catch (error) { /* settles as error */ }
                }
            }
            return faces.map(face => ({
                family: face.family, weight: face.weight,
                style: face.style, status: face.status,
            }));
        }"""
    )
    return {
        (face["family"], str(face["weight"]), face["style"]): face["status"] for face in reported
    }


def _cells(page: Page, sheet_index: int, kind: str) -> list[str]:
    """Return one sheet's cell card numbers in DOM order, '' for a blank cell."""
    return page.evaluate(
        """([index, kind]) => {
            const sheet = document.querySelectorAll('.sheet')[index];
            return [...sheet.querySelectorAll('.cell.' + kind)]
                .map(cell => cell.dataset.card || '');
        }""",
        [sheet_index, kind],
    )


def _open_written(page: Page, path: Path) -> None:
    """Load the written document from ``file://`` at print media."""
    page.goto(path.as_uri(), wait_until="load")
    page.emulate_media(media="print")


# --------------------------------------------------------------------------- #
# Case 1: the pure mirroring functions
# --------------------------------------------------------------------------- #


def test_back_cell_mirrors_the_position_on_every_grid() -> None:
    """For every grid and cell, back_cell(r, c) holds r*C + (C−1−c): a row swap."""
    renderer = _renderer()
    seen: dict[str, list[list[int]]] = {}
    for grid, (rows, capacity) in GRIDS.items():
        columns = capacity // rows
        assert columns == 2
        for row in range(rows):
            assert [renderer.front_cell(row, column, columns) for column in range(columns)] == [
                row * columns,
                row * columns + 1,
            ]
            assert [renderer.back_cell(row, column, columns) for column in range(columns)] == [
                row * columns + 1,
                row * columns,
            ]
        positions = sorted(
            renderer.back_cell(row, column, columns)
            for row in range(rows)
            for column in range(columns)
        )
        assert positions == list(range(rows * columns)), "the mirror must be a permutation"
        seen[grid] = [
            [renderer.back_cell(row, column, columns) for column in range(columns)]
            for row in range(rows)
        ]
    assert seen["2x2"] == [[1, 0], [3, 2]]
    assert seen["2x6"] == [[1, 0], [3, 2], [5, 4], [7, 6], [9, 8], [11, 10]]
    with pytest.raises(renderer.Refusal):
        renderer.parse_grid("3x4")
    with pytest.raises(renderer.Refusal):
        renderer.parse_grid("2x0")
    assert renderer.parse_grid("2x6") == (2, 6)
    print("back_cell:", seen)


# --------------------------------------------------------------------------- #
# Case 2: sheets, pages and the blank slots
# --------------------------------------------------------------------------- #


def test_sheets_and_pages_for_four_five_and_nine_cards(tmp_path: Path) -> None:
    """4, 5 and 9 cards on four slots give 1, 2 and 3 sheets, and the blanks stay empty."""
    executable = _browser_or_fail()
    observed: dict[int, tuple[int, int]] = {}
    for count, sheets in ((4, 1), (5, 2), (9, 3)):
        deck = _write(tmp_path, _deck(_cards(count)), name=f"cards-{count}")
        out = tmp_path / f"out-{count}"
        result = _run(deck, out, browser=executable)
        assert result.returncode == 0, result.stderr
        report = _report(out)
        assert report["sheets"] == sheets
        assert report["pages"] == sheets * 2
        pages, boxes = _pdf_boxes(out / f"{deck.stem}.pdf")
        assert pages == sheets * 2, "a sheet is exactly two pages"
        assert boxes == [LETTER_PT] * pages

        document = (out / f"{deck.stem}.html").read_text(encoding="utf-8")
        assert document.count('<div class="cell front-cell"') == sheets * 4
        assert document.count('<div class="cell back-cell"') == sheets * 4
        assert document.count("data-card=") == count * 2, "one front and one back cell per card"
        blank_cells = document.count('<div class="cell back-cell"></div>')
        assert blank_cells == sheets * 4 - count, "unused cells must be empty"
        observed[count] = (report["sheets"], report["pages"])
    print("sheets/pages by card count:", observed)


# --------------------------------------------------------------------------- #
# Case 3: page geometry for every grid and both page sizes
# --------------------------------------------------------------------------- #


def test_page_geometry_for_every_grid_and_page_size(tmp_path: Path) -> None:
    """Every grid on Letter and A4 prints even pages at the paper's own size, N−1 row cuts."""
    executable = _browser_or_fail()
    observed: dict[str, tuple[int, tuple[float, float]]] = {}
    for page_size, nominal in (("letter", LETTER_PT), ("a4", A4_PT)):
        for grid, (rows, capacity) in GRIDS.items():
            name = f"{page_size}-{grid}"
            deck = _write(
                tmp_path,
                _deck(
                    _cards(capacity),
                    page_size=page_size,
                    grid=grid,
                    cards_per_page=capacity,
                    scale=MEASURED_SCALE[grid],
                ),
                name=name,
            )
            out = tmp_path / f"out-{name}"
            result = _run(deck, out, browser=executable)
            assert result.returncode == 0, result.stderr
            report = _report(out)
            assert (report["grid"], report["page_size"]) == (grid, page_size)
            assert report["pages"] % 2 == 0
            pages, boxes = _pdf_boxes(out / f"{name}.pdf")
            assert pages == report["pages"] == 2
            for box in boxes:
                assert box == pytest.approx(nominal, abs=0.5), (
                    f"{name} page box {box} is not the paper's size {nominal}"
                )
            document = (out / f"{name}.html").read_text(encoding="utf-8")
            assert document.count('<div class="cut-h"') == 2 * (rows - 1), "N−1 row cuts per page"
            observed[name] = (pages, boxes[0])
    print("page geometry:", observed)


# --------------------------------------------------------------------------- #
# Case 4 and 5: the fit gate can fail, and can pass
# --------------------------------------------------------------------------- #


def test_an_overflowing_card_fails_the_run_after_writing_both_artefacts(
    tmp_path: Path,
) -> None:
    """An over-long definition measures > 0, sets pass false, and exits 1 with its files."""
    executable = _browser_or_fail()
    cards = [
        _card(1, "plant"),
        _card(2, "river"),
        _card(3, "garden"),
        _card(4, "friend", LONG_DEF, LONG_EX),
    ]
    deck = _write(tmp_path, _deck(cards))
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 1, "pass: false is exit 1"
    report = _report(out)
    long_entry = next(entry for entry in report["cards"] if entry["n"] == 4)
    assert long_entry["overflow_px"] == 201, "the reported number is the top-aligned one"
    assert report["max_overflow_px"] == 201
    assert report["pass"] is False
    assert (out / "deck.pdf").is_file(), "the failing sheet is still written"
    assert (out / "fit_report.json").is_file()
    print("overflow:", long_entry["overflow_px"], "exit", result.returncode)


def test_a_fitting_deck_passes_and_exits_zero(tmp_path: Path) -> None:
    """A deck that fits reports every overflow 0, pass true and exit 0."""
    executable = _browser_or_fail()
    deck = _write(tmp_path, _deck(_cards(4)))
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 0, result.stderr
    report = _report(out)
    assert [entry["overflow_px"] for entry in report["cards"]] == [0, 0, 0, 0]
    assert report["max_overflow_px"] == 0
    assert report["colophon_overflow_px"] == 0
    assert report["pass"] is True
    assert (out / "deck.pdf").is_file() and (out / "deck.html").is_file()


# --------------------------------------------------------------------------- #
# Case 6 and 7: the dark theme refuses print, and previews
# --------------------------------------------------------------------------- #


def test_a_dark_print_run_refuses_and_writes_only_the_html(tmp_path: Path) -> None:
    """theme: dark exits 2 with the one §5.5 line and leaves exactly the HTML behind."""
    deck = _write(tmp_path, _deck(_cards(4), theme="dark"))
    out = tmp_path / "out"
    result = _run(deck, out)
    assert result.returncode == 2, "the dark refusal is a usage exit (2)"
    assert _one_line(result) == DARK_LINE
    assert "color" in result.stderr and "mono" in result.stderr
    assert set(os.listdir(out)) == {"deck.html"}, "no PDF and no fit report on a dark run"
    assert 'class="theme-dark' in (out / "deck.html").read_text(encoding="utf-8")


def test_a_dark_preview_writes_its_png_and_no_report(tmp_path: Path) -> None:
    """A dark preview exits 0, writes the sheet-sized PNG, no report, and records overflow."""
    executable = _browser_or_fail()
    cards = _cards(4)
    cards[1] = _card(2, "river", LONG_DEF, LONG_EX)
    deck = _write(tmp_path, _deck(cards, theme="dark"))
    out = tmp_path / "out"
    result = _run(deck, out, "--preview", "2", browser=executable)
    assert result.returncode == 0, result.stderr
    assert not (out / "fit_report.json").exists(), "a preview must not overwrite a print report"
    assert not (out / "deck.pdf").exists(), "a preview writes no PDF"
    png = out / "preview-card-2.png"
    assert png.is_file()
    with Image.open(png) as image:
        assert image.size == LETTER_PNG, "the PNG is the whole sheet at device scale 2"
    entry = json.loads(result.stdout.splitlines()[0])
    assert entry["n"] == 2 and entry["overflow_px"] > 0, "the preview is the diagnostic path"
    print("dark preview entry:", entry)


# --------------------------------------------------------------------------- #
# Case 8: the credits, and the colophon's printed fit
# --------------------------------------------------------------------------- #


def test_the_colophon_credits_what_the_deck_uses(tmp_path: Path) -> None:
    """Only the provenance present is credited, and every mandated string reaches the PDF."""
    executable = _browser_or_fail()
    pdftotext = shutil.which("pdftotext")
    if pdftotext is None:
        pytest.fail("pdftotext is required by the slice's proof contract and was not found")
    plain = [_card(index + 1, POOL[index], week=1 if index < 2 else 2) for index in range(4)]
    mixed = [
        _card(1, "plant"),
        _card(2, "river", source="oewn-2026"),
        _card(3, "garden", source="tatoeba-cc0"),
        _card(4, "friend"),
    ]
    extracted: dict[str, str] = {}
    for name, cards in (("plain", plain), ("mixed", mixed)):
        deck = _write(tmp_path, _deck(cards), name=name)
        out = tmp_path / f"out-{name}"
        result = _run(deck, out, browser=executable)
        assert result.returncode == 0, result.stderr
        assert _report(out)["colophon_overflow_px"] == 0
        dumped = subprocess.run(
            [pdftotext, str(out / f"{name}.pdf"), "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        assert dumped.returncode == 0, dumped.stderr
        extracted[name] = re.sub(r"[ \t]*\n[ \t]*", " ", dumped.stdout)

    mandated = [
        "VOCABCARD",
        "Backyard Words",
        "Weeks 1–2",
        "https://creativecommons.org/licenses/by-sa/4.0/",
        "Wiktionary contributors via kaikki.org",
    ]
    for needle in mandated:
        assert needle in extracted["plain"], f"pdftotext lost {needle!r}"
    assert "Open English WordNet" not in extracted["plain"], "a deck with no OEWN example credits"
    assert "Tatoeba" not in extracted["plain"], "a deck with no Tatoeba example credits"
    assert "Open English WordNet team and Princeton WordNet (CC BY 4.0)" in extracted["mixed"]
    assert "Tatoeba contributors (CC0 1.0)" in extracted["mixed"]
    print("colophon:", [line for line in extracted["mixed"].splitlines() if "CC BY-SA" in line])


def test_an_overlong_colophon_fails_the_run(tmp_path: Path) -> None:
    """A title that cannot print in the band is measured, never ellipsized, and fails."""
    executable = _browser_or_fail()
    title = "Rainforest Animals: " + "an extremely long deck title " * 12
    deck = _write(tmp_path, _deck(_cards(4), title=title))
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 1
    report = _report(out)
    assert report["colophon_overflow_px"] > 0
    assert report["pass"] is False
    assert report["colophon_clearance_in"] >= report["colophon_clearance_floor_in"], (
        "the band overflows while its ink still clears: fit and clearance are independent"
    )
    print("colophon overflow:", report["colophon_overflow_px"])


# --------------------------------------------------------------------------- #
# Case 18: the colophon's painted-ink clearance (R-18)
# --------------------------------------------------------------------------- #


def test_the_worst_case_colophon_records_its_painted_ink_clearance(tmp_path: Path) -> None:
    """The report carries the ink reading and the floor it is judged against (R-18).

    The worst-case credit set is a long title, the full CC BY-SA 4.0 URL and the whole
    derived credit set wrapping to two 6pt lines. On build 1223 the lowest painted ink
    sits at 0.2422in, inside the 0.25in driver default and above the 0.20in floor; the
    run passes and prints the reading rather than failing the sheet the design makes.
    """
    executable = _browser_or_fail()
    cards = [
        _card(1, "plant"),
        _card(2, "river", source="oewn-2026"),
        _card(3, "garden", source="tatoeba-cc0"),
        _card(4, "friend"),
    ]
    deck = _write(tmp_path, _deck(cards, title=LONG_TITLE), name="worst")
    readings: list[float] = []
    for name in ("first", "second"):
        out = tmp_path / name
        result = _run(deck, out, browser=executable)
        assert result.returncode == 0, result.stderr
        report = _report(out)
        assert report["colophon_clearance_floor_in"] == 0.20, "the floor the code reads"
        assert report["colophon_overflow_px"] == 0
        assert report["pass"] is True
        reading = report["colophon_clearance_in"]
        assert 0.23 <= reading < 0.25, (
            f"painted ink at {reading}in is not where the audit measured it, and the "
            "driver's 0.25in is not the floor"
        )
        readings.append(reading)
        print(f"clearance run {name}: {reading}in at {report['browser_version']}")
    assert readings[0] == readings[1], "two runs of one deck record the same clearance"


def test_a_three_line_colophon_fits_its_band_and_fails_clearance(tmp_path: Path) -> None:
    """Fit and clearance are independent: three 6pt lines fit the band but sit too low.

    A verbatim licence long enough to wrap the credit zone to three lines overflows
    nothing — ``colophon_overflow_px`` is 0 — while the lowest ink falls below the
    0.20in floor. The run fails with one stderr line naming the reading and the floor.
    """
    executable = _browser_or_fail()
    licence = (
        "Custom licence: attribution to the deck's author is required for every "
        "redistributed copy in any medium, and no derivative may remove this notice"
    )
    cards = [
        _card(1, "plant", source="oewn-2026"),
        _card(2, "river", source="tatoeba-cc0"),
        _card(3, "garden", source="oewn-2026"),
        _card(4, "friend", source="tatoeba-cc0"),
    ]
    deck = _write(tmp_path, _deck(cards, licence=licence, title=LONG_TITLE), name="three-line")
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 1, "a clearance below the floor exits 1"
    report = _report(out)
    assert report["colophon_overflow_px"] == 0, "three 6pt lines still fit the 0.44in band"
    assert report["max_overflow_px"] == 0
    reading = report["colophon_clearance_in"]
    assert 0.15 <= reading < report["colophon_clearance_floor_in"], (
        f"{reading}in is not three lines' worth of clearance below the floor"
    )
    assert report["pass"] is False
    line = _one_line(result)
    assert f"{reading:.4f}in" in line and "0.20in floor" in line and "colophon" in line
    assert (out / "three-line.pdf").is_file() and (out / "fit_report.json").is_file()
    print("three-line clearance:", line)


def test_the_colophon_clearance_floor_is_the_constant_the_gate_reads() -> None:
    """R-18's structural half: one constant, read by the gate and written to the report."""
    source = RENDERER.read_text(encoding="utf-8")
    assert "UNPRINTABLE_MARGIN_IN" not in source, "the unread 0.25in constant must not survive"
    assert "colophon clearance" in source and "floor (painted ink)" in source, (
        "the exit-1 message names the colophon, the reading and the floor"
    )
    assert _renderer().COLOPHON_CLEARANCE_FLOOR_IN == 0.20
    tree = ast.parse(source)
    build = next(
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "build_report"
    )
    names = {node.id for node in ast.walk(build) if isinstance(node, ast.Name)}
    assert "COLOPHON_CLEARANCE_FLOOR_IN" in names, "the pass gate must read the floor"
    keys = {
        key.value
        for node in ast.walk(build)
        if isinstance(node, ast.Dict)
        for key in node.keys
        if isinstance(key, ast.Constant)
    }
    assert {"colophon_clearance_in", "colophon_clearance_floor_in"} <= keys
    print("structural: floor 0.20 read by build_report; dead constant gone")


# --------------------------------------------------------------------------- #
# Case 9: an unapproved card
# --------------------------------------------------------------------------- #


def test_a_null_approval_hash_refuses_print_and_the_preview_renders_it(tmp_path: Path) -> None:
    """Print refuses the null-hash card by name before writing anything; preview renders it."""
    executable = _browser_or_fail()
    cards = _cards(4)
    cards[2] = _card(3, "garden", approval=None)
    deck = _write(tmp_path, _deck(cards))
    out = tmp_path / "out"
    refused = _run(deck, out, browser=executable)
    assert refused.returncode == 1
    line = _one_line(refused)
    assert "card 3" in line and "approval_hash" in line
    assert not out.exists(), "an unapproved card writes nothing"

    preview = _run(deck, out, "--preview", "3", browser=executable)
    assert preview.returncode == 0, preview.stderr
    assert (out / "preview-card-3.png").is_file()
    assert json.loads(preview.stdout.splitlines()[0])["n"] == 3
    print("refusal:", line)


def test_a_preview_outside_the_deck_names_the_range(tmp_path: Path) -> None:
    """--preview n outside the deck's numbers exits 1 naming the range."""
    deck = _write(tmp_path, _deck(_cards(4)))
    result = _run(deck, tmp_path / "out", "--preview", "9")
    assert result.returncode == 1
    line = _one_line(result)
    assert "1–4" in line
    print("preview range:", line)


# --------------------------------------------------------------------------- #
# Case 10: the four-face gate and the undeclared family
# --------------------------------------------------------------------------- #


def test_the_font_gate_refuses_each_missing_face(tmp_path: Path) -> None:
    """Deleting each of the four faces in turn exits 1 naming that face and its src."""
    executable = _browser_or_fail()
    plugin = _plugin_copy(tmp_path)
    renderer = plugin / "scripts" / "render_duplex.py"
    deck = _write(tmp_path, _deck(_cards(4)), name="faces")
    reported: dict[str, str] = {}
    for key, family, weight, style, relative in _renderer().FACES:
        font = plugin / "fonts" / relative
        original = font.read_bytes()
        font.unlink()
        try:
            result = _run(deck, tmp_path / f"out-{key}", browser=executable, renderer=renderer)
        finally:
            font.write_bytes(original)
        assert result.returncode == 1, f"deleting {relative} must refuse the run"
        line = _one_line(result)
        assert family in line and str(font.resolve().as_uri()) in line
        assert not (tmp_path / f"out-{key}" / "fit_report.json").exists()
        reported[key] = line
    print("font refusals:", reported)


def test_the_width_probe_catches_an_undeclared_family(tmp_path: Path) -> None:
    """A stylesheet naming a family with no @font-face is caught by the measured width."""
    executable = _browser_or_fail()
    plugin = _plugin_copy(tmp_path)
    renderer = plugin / "scripts" / "render_duplex.py"
    stylesheet = plugin / "templates" / "styles.css"
    original = stylesheet.read_text(encoding="utf-8")
    declared = '--face-back: "Source Serif 4", Georgia, "Times New Roman", serif;'
    assert declared in original
    stylesheet.write_text(
        original.replace(declared, '--face-back: "Source Serif Four", Georgia, serif;'),
        encoding="utf-8",
    )
    try:
        deck = _write(tmp_path, _deck(_cards(4)), name="undeclared")
        result = _run(deck, tmp_path / "out", browser=executable, renderer=renderer)
    finally:
        stylesheet.write_text(original, encoding="utf-8")
    assert result.returncode == 1, "an undeclared family must not print in a fallback face"
    line = _one_line(result)
    assert "Source Serif Four" in line and "undeclared" in line
    print("width probe:", line)


def test_the_real_tree_loads_all_four_faces(request: pytest.FixtureRequest, tmp_path: Path) -> None:
    """The four bundled faces report loaded on the written document, on the real tree."""
    executable = _browser_or_fail()
    deck = _write(tmp_path, _deck(_cards(4)))
    out = tmp_path / "out"
    result = _run(deck, out, "--preview", "1", browser=executable)
    assert result.returncode == 0, result.stderr
    browser: Browser = request.getfixturevalue("browser")
    page = browser.new_page()
    try:
        _open_written(page, out / "deck.html")
        statuses = _font_statuses(page)
    finally:
        page.close()
    expected = {
        ("Atkinson Hyperlegible", "400", "normal"): "loaded",
        ("Atkinson Hyperlegible", "700", "normal"): "loaded",
        ("Source Serif 4", "200 900", "normal"): "loaded",
        ("Source Serif 4", "200 900", "italic"): "loaded",
    }
    assert {key: statuses[key] for key in expected} == expected
    print("faces:", expected)


# --------------------------------------------------------------------------- #
# Case 11: browser resolution
# --------------------------------------------------------------------------- #


def _fake_build(root: Path, name: str, relative: str) -> Path:
    """Create a cache entry shaped like a Playwright build with a placeholder binary."""
    executable = root / name / relative
    executable.parent.mkdir(parents=True, exist_ok=True)
    executable.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    executable.chmod(0o755)
    return executable


def test_browser_resolution_orders_builds_as_integers(tmp_path: Path) -> None:
    """1223 outranks 999, the headless shell wins a tie, and no browser is ever installed."""
    renderer = _renderer()
    cache = tmp_path / "ms-playwright"
    _fake_build(cache, "chromium-999", "chrome-mac-arm64/Chromium.app/Contents/MacOS/Chromium")
    expected = _fake_build(
        cache, "chromium-1223", "chrome-mac-arm64/Chromium.app/Contents/MacOS/Chromium"
    )
    resolved, build = renderer.resolve_browser(None, {"PLAYWRIGHT_BROWSERS_PATH": str(cache)})
    assert resolved == expected.resolve() and build == 1223

    shell = _fake_build(
        cache,
        "chromium_headless_shell-1223",
        "chrome-headless-shell-mac-arm64/chrome-headless-shell",
    )
    resolved, build = renderer.resolve_browser(None, {"PLAYWRIGHT_BROWSERS_PATH": str(cache)})
    assert resolved == shell.resolve() and build == 1223, "the headless shell wins a tie"

    with pytest.raises(renderer.Refusal):
        renderer.resolve_browser(None, {"PLAYWRIGHT_BROWSERS_PATH": str(tmp_path / "nothing")})

    deck = _write(tmp_path, _deck(_cards(4)), name="browser")
    bogus = _run(deck, tmp_path / "out", browser=tmp_path / "missing-chromium")
    assert bogus.returncode == 1
    assert "Traceback" not in bogus.stderr, "a bad --chromium is one line, not a traceback"
    assert "is not an executable file" in _one_line(bogus)

    calls = [
        node
        for node in ast.walk(ast.parse(RENDERER.read_text(encoding="utf-8")))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "subprocess"
    ]
    assert len(calls) == 1 and calls[0].func.attr == "run", "one subprocess call site"
    called = ast.dump(calls[0])
    assert "'--version'" in called and "install" not in called.lower(), "only --version is run"
    print("resolution: 1223 over 999, shell wins the tie, no install path")


# --------------------------------------------------------------------------- #
# Case 12: the report's shape
# --------------------------------------------------------------------------- #


def test_the_fit_report_is_sorted_and_carries_its_auditable_fields(tmp_path: Path) -> None:
    """vocabcard.fit/v1: sorted, timestamp-free, with browser, version, digests and positions."""
    executable = _browser_or_fail()
    deck = _write(tmp_path, _deck(_cards(4)))
    out = tmp_path / "out"
    assert _run(deck, out, browser=executable).returncode == 0
    raw = (out / "fit_report.json").read_text(encoding="utf-8")
    report = json.loads(raw)
    assert raw == json.dumps(report, indent=2, sort_keys=True) + "\n", "keys must be sorted"
    assert report["schema"] == "vocabcard.fit/v1"
    assert "timestamp" not in raw.lower() and "date" not in report
    assert report["browser"].startswith("/") and "1223" in report["browser_version"]
    assert set(report["fonts"]) == {
        "atkinson-regular",
        "atkinson-bold",
        "source-serif-roman",
        "source-serif-italic",
    }
    assert all(re.fullmatch(r"[a-f0-9]{64}", digest) for digest in report["fonts"].values())
    assert report["split"] == {
        "rule": "text_budget_v1",
        "applied": True,
        "budget_chars": 369,
        "floors": {"definition_chars": 1, "example_words": 4},
    }
    for entry in report["cards"]:
        assert set(entry) == {
            "n",
            "sheet",
            "row",
            "col",
            "back_row",
            "back_col",
            "overflow_px",
            "definition_chars",
            "example_chars",
            "split_violations",
        }
        assert entry["split_violations"] == []
    assert [entry["back_col"] for entry in report["cards"]] == [1, 0, 1, 0]
    assert [entry["back_row"] for entry in report["cards"]] == [0, 0, 1, 1]
    print("report:", {key: report[key] for key in ("schema", "pages", "browser_version", "pass")})


# --------------------------------------------------------------------------- #
# Case 13: the parity wiring in the written document
# --------------------------------------------------------------------------- #


def test_the_written_html_mirrors_its_back_cells(
    request: pytest.FixtureRequest, tmp_path: Path
) -> None:
    """Each back page's data-card order is its front page's rows, each row reversed."""
    executable = _browser_or_fail()
    cards = _cards(10)
    deck = _write(
        tmp_path, _deck(cards, grid="2x4", cards_per_page=8, scale="standard"), name="parity"
    )
    out = tmp_path / "out"
    assert _run(deck, out, browser=executable).returncode == 0
    numbers = [str(card["n"]) for card in cards]
    expected: list[list[str]] = []
    for sheet in range(2):
        page_cards = numbers[sheet * 8 : sheet * 8 + 8]
        front = page_cards + [""] * (8 - len(page_cards))
        back: list[str] = []
        for row in range(4):
            back.extend([front[row * 2 + 1], front[row * 2]])
        expected.extend([front, back])

    browser: Browser = request.getfixturevalue("browser")
    page = browser.new_page()
    try:
        _open_written(page, out / "parity.html")
        observed = [
            _cells(page, index, "front-cell" if index % 2 == 0 else "back-cell")
            for index in range(4)
        ]
    finally:
        page.close()
    assert observed == expected, "the back page must mirror only the cell position"
    print("parity:", observed)


# --------------------------------------------------------------------------- #
# Case 14: A4 geometry
# --------------------------------------------------------------------------- #


def test_a4_pages_and_cells_are_the_paper_asked_for(
    request: pytest.FixtureRequest, tmp_path: Path
) -> None:
    """A4 prints 595.28x841.89pt of page and a 105 x 142.91mm cell, with no re-scaling.

    The page box the pinned Chromium writes is quantised to 1/300in (594.96 x 841.92pt
    for 210x297mm), so the assertion is to half a point and the observed box is printed.
    """
    executable = _browser_or_fail()
    deck = _write(tmp_path, _deck(_cards(4), page_size="a4"), name="a4")
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 0, result.stderr
    pages, boxes = _pdf_boxes(out / "a4.pdf")
    assert pages == 2
    assert boxes[0] == pytest.approx(A4_PT, abs=0.5), f"observed A4 page box {boxes[0]}"

    browser: Browser = request.getfixturevalue("browser")
    page = browser.new_page()
    try:
        _open_written(page, out / "a4.html")
        rect = page.eval_on_selector(
            ".cell",
            "el => { const r = el.getBoundingClientRect();"
            " return {width: r.width, height: r.height}; }",
        )
    finally:
        page.close()
    cell_mm = (rect["width"] / PX_PER_MM, rect["height"] / PX_PER_MM)
    assert cell_mm[0] == pytest.approx(105.0, abs=0.05)
    assert cell_mm[1] == pytest.approx(142.91, abs=0.05)
    print("a4 page box:", boxes[0], "cell mm:", cell_mm)


# --------------------------------------------------------------------------- #
# Case 15: the written document is self-contained
# --------------------------------------------------------------------------- #


def test_the_written_html_is_self_contained(request: pytest.FixtureRequest, tmp_path: Path) -> None:
    """The written HTML inlines the stylesheet, points at absolute file:// fonts, and loads."""
    executable = _browser_or_fail()
    deck = _write(tmp_path, _deck(_cards(4)), name="standalone")
    out = tmp_path / "out"
    assert _run(deck, out, browser=executable).returncode == 0
    document = (out / "standalone.html").read_text(encoding="utf-8")
    assert "<link" not in document, "the stylesheet must be inlined, not linked"
    assert "--cell-pad: 0.18in" in document and ".back-cell" in document
    sources = re.findall(r'url\("([^"]+)"\)', document)
    assert sources and all(source.startswith("file://") for source in sources), sources
    assert len(sources) == 8, "four faces on each of the two pages"

    browser: Browser = request.getfixturevalue("browser")
    page = browser.new_page()
    try:
        _open_written(page, out / "standalone.html")
        statuses = _font_statuses(page)
    finally:
        page.close()
    assert set(statuses.values()) == {"loaded"}, "the written HTML finds its own faces"
    print("self-contained sources:", sources[0])


# --------------------------------------------------------------------------- #
# R-15: the browser gate fails rather than skips
# --------------------------------------------------------------------------- #


def test_browser_backed_cases_fail_rather_than_skip_without_a_browser(tmp_path: Path) -> None:
    """With no cached browser each case fails; the opt-out skips it by name."""
    empty = tmp_path / "empty-cache"
    empty.mkdir()
    environment = {
        key: value
        for key, value in os.environ.items()
        if key
        not in {"VOCABCARD_ALLOW_NO_BROWSER", "PLAYWRIGHT_CHROMIUM", "PLAYWRIGHT_BROWSERS_PATH"}
    }
    environment["PLAYWRIGHT_BROWSERS_PATH"] = str(empty)
    command = [
        sys.executable,
        "-m",
        "pytest",
        str(Path(__file__).resolve()),
        "-k",
        "fitting_deck",
        "-v",
        "--no-header",
        "-p",
        "no:cacheprovider",
    ]
    failed = subprocess.run(command, capture_output=True, text=True, env=environment, check=False)
    assert failed.returncode != 0, "a missing browser must not let the suite pass"
    assert "no cached Chromium" in failed.stdout + failed.stderr
    assert "1 failed" in failed.stdout, "the case must be reported as failed"
    assert "SKIPPED" not in failed.stdout and "passed" not in failed.stdout.split("deselected")[0]

    environment["VOCABCARD_ALLOW_NO_BROWSER"] = "1"
    skipped = subprocess.run(command, capture_output=True, text=True, env=environment, check=False)
    assert skipped.returncode == 0
    assert "1 skipped" in skipped.stdout
    assert "test_a_fitting_deck_passes_and_exits_zero" in skipped.stdout, (
        "the skip report must name the case it silenced"
    )
    print("browser gate: fails without a browser, skips by explicit opt-out")


# --------------------------------------------------------------------------- #
# The named preconditions (R-11)
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize(
    ("deck_kwargs", "needle"),
    [
        ({"cards": []}, "has no cards"),
        ({"grid": "3x4"}, "not a 2xN grid"),
        ({"cards_per_page": 6}, "grid"),
    ],
)
def test_layout_preconditions_refuse_before_writing(
    tmp_path: Path, deck_kwargs: dict[str, Any], needle: str
) -> None:
    """An empty deck, an unparsable grid and an over-full grid each exit 1 with one line."""
    options = dict(deck_kwargs)
    cards = options.pop("cards", _cards(4))
    deck = _write(tmp_path, _deck(cards, **options))
    out = tmp_path / "out"
    result = _run(deck, out)
    assert result.returncode == 1
    line = _one_line(result)
    assert needle in line
    assert not out.exists(), "a refused run writes nothing"
    print("precondition:", line)


def test_an_empty_example_sentence_is_refused(tmp_path: Path) -> None:
    """A card with no example is a layout guard-rail refusal, named by its number."""
    cards = _cards(4)
    cards[1] = _card(2, "river", SHORT_DEF, " ")
    deck = _write(tmp_path, _deck(cards))
    out = tmp_path / "out"
    result = _run(deck, out)
    assert result.returncode == 1
    line = _one_line(result)
    assert "card 2" in line and "example_sentence" in line
    assert not out.exists()
    print("precondition:", line)


def test_the_deck_is_the_only_source_of_geometry(tmp_path: Path) -> None:
    """The report's geometry is the deck's, and there is no flag that could override it."""
    executable = _browser_or_fail()
    deck = _write(
        tmp_path, _deck(_cards(6), grid="2x3", cards_per_page=6, scale="large", theme="mono")
    )
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 0, result.stderr
    report = _report(out)
    assert (report["grid"], report["cards_per_page"]) == ("2x3", 6)
    assert (report["type_scale"], report["theme"]) == ("large", "mono")
    help_text = subprocess.run(
        [sys.executable, str(RENDERER), "--help"], capture_output=True, text=True, check=False
    ).stdout
    assert "--preview" in help_text and "--chromium" in help_text
    assert "grid" not in help_text and "page-size" not in help_text
    document = (out / "deck.html").read_text(encoding="utf-8")
    assert 'class="theme-mono scale-large"' in document
    assert html.escape(SHORT_DEF) in document


# --------------------------------------------------------------------------- #
# Case 16: the split rule in the report (US2, R-11)
# --------------------------------------------------------------------------- #

LINT = PLUGIN / "scripts" / "lint.py"


def _lint() -> ModuleType:
    """Return the linter module the renderer itself loaded, asserting it is this file."""
    module = _renderer().lint_module()
    assert Path(module.__file__).resolve() == LINT
    assert importlib.import_module("vocabcard_lint") is module
    return module


def test_the_renderer_gates_with_the_linters_own_function_object() -> None:
    """Case 16: ``render.split_rule is lint.split_rule`` — identity, not equal constants."""
    renderer = _renderer()
    lint = _lint()
    assert renderer.split_rule is lint.split_rule
    assert lint.split_rule.__module__ == "vocabcard_lint"
    assert callable(renderer.split_rule)


def test_the_split_block_carries_the_rules_own_units() -> None:
    """Case 16: the block names the rule, its floors in the rule's units, and the band's B."""
    renderer = _renderer()
    lint = _lint()
    for layout in (
        renderer.Layout(
            page_size="letter",
            page=renderer.PAGE_SIZES["letter"],
            grid="2x2",
            columns=2,
            rows=2,
            cards_per_page=4,
            type_scale="extra-large",
            theme="color",
        ),
        renderer.Layout(
            page_size="letter",
            page=renderer.PAGE_SIZES["letter"],
            grid="2x3",
            columns=2,
            rows=3,
            cards_per_page=6,
            type_scale="large",
            theme="color",
        ),
    ):
        block = renderer.split_block(layout)
        assert block == {
            "rule": lint.SPLIT_RULE,
            "applied": True,
            "budget_chars": lint.BUDGET_CHARS[(layout.grid, layout.type_scale)],
            "floors": {
                "definition_chars": lint.DEFINITION_FLOOR_CHARS,
                "example_words": lint.EXAMPLE_FLOOR_WORDS,
            },
        }
        print("split:", layout.grid, layout.type_scale, block["budget_chars"], block["floors"])


def test_a_card_over_the_maximum_fails_the_run_and_names_the_rule(tmp_path: Path) -> None:
    """Case 16: the report's ``pass`` goes false and the card's violation is named."""
    executable = _browser_or_fail()
    cards = _cards(4)
    cards[0] = _card(1, "plant", SHORT_DEF, "yy " * 130)
    deck = _write(tmp_path, _deck(cards), name="over")
    out = tmp_path / "out"
    result = _run(deck, out, browser=executable)
    assert result.returncode == 1, result.stderr
    report = _report(out)
    assert report["pass"] is False
    assert report["cards"][0]["split_violations"] == ["shared_budget"]
    assert all(entry["split_violations"] == [] for entry in report["cards"][1:])
    assert report["split"]["applied"] is True
    print(
        "split gate:",
        report["cards"][0]["split_violations"],
        "max_overflow_px",
        report["max_overflow_px"],
    )


def test_an_unmeasured_layout_is_refused_before_anything_is_written(tmp_path: Path) -> None:
    """Case 16: R-06 in the renderer — no number, no render, one named line and no artefacts."""
    deck = _write(
        tmp_path,
        _deck(_cards(4), grid="2x4", cards_per_page=8, scale="extra-large"),
        name="unmeasured",
    )
    out = tmp_path / "out"
    result = _run(deck, out)
    assert result.returncode == 1
    assert "Traceback" not in result.stderr
    line = _one_line(result)
    assert "no text budget measured for 2x4/extra-large" in line
    assert "2x2/extra-large" in line and "2x6/compact" in line
    assert not out.exists()
    print("unmeasured:", line)


def test_an_unimportable_rule_module_is_one_named_line(tmp_path: Path) -> None:
    """Case 16: a broken ``lint.py`` is a refusal naming it, never a traceback."""
    plugin = _plugin_copy(tmp_path)
    scripts = plugin / "scripts"
    (scripts / "lint.py").write_text(
        "raise ImportError('the rule module is gone')\n", encoding="utf-8"
    )
    deck = _write(tmp_path, _deck(_cards(4)), name="broken-rule")
    out = tmp_path / "out"
    result = _run(deck, out, renderer=scripts / "render_duplex.py")
    assert result.returncode == 1
    assert "Traceback" not in result.stderr
    line = _one_line(result)
    assert "cannot import the text-budget rule" in line and "lint.py" in line
    assert "no split term was applied" in line
    assert not out.exists()
    print("broken rule:", line)


# --------------------------------------------------------------------------- #
# Case 17: the capacity table (US10, R-16)
# --------------------------------------------------------------------------- #

CAPACITY = PLUGIN / "data" / "capacity.json"
# The six band/layout pairs of §5.7: band, grid, type scale, definition pt, example pt.
CAPACITY_BANDS = {
    "k-2": ("2x2", "extra-large", 20.0, 15.0),
    "3-5": ("2x3", "large", 17.0, 13.0),
    "6-8": ("2x4", "standard", 14.0, 11.0),
    "9-12": ("2x4", "standard", 14.0, 11.0),
    "college": ("2x5", "compact-medium", 12.0, 9.5),
    "gre": ("2x6", "compact", 10.5, 8.5),
}


def test_the_capacity_table_is_six_paired_curves_labelled_evidence_not_a_rule() -> None:
    """Case 17: six measured rows, each full, with its exact minimum paired total as evidence."""
    document = json.loads(CAPACITY.read_text(encoding="utf-8"))
    assert document["schema"] == "vocabcard.capacity/v1"
    rows = document["rows"]
    assert [row["band"] for row in rows] == list(CAPACITY_BANDS)

    faces = {"atkinson-regular", "atkinson-bold", "source-serif-roman", "source-serif-italic"}
    for row in rows:
        grid, scale, definition_pt, example_pt = CAPACITY_BANDS[row["band"]]
        assert (row["grid"], row["type_scale"]) == (grid, scale)
        assert (row["definition_pt"], row["example_pt"]) == (definition_pt, example_pt)
        definition_max = row["definition_capacity_chars"]
        example_max = row["example_capacity_chars"]
        assert isinstance(definition_max, int) and definition_max > 0
        assert isinstance(example_max, int) and example_max > 0
        assert row["browser"].startswith("/") and "build 1223" in row["browser_version"]
        assert set(row["fonts"]) == faces
        assert all(re.fullmatch(r"[a-f0-9]{64}", digest) for digest in row["fonts"].values())
        pairs = row["pairs"]
        assert pairs, f"{row['band']} records no pair"
        for point in pairs:
            assert set(point) == {"definition_chars", "example_chars"}
            assert 1 <= point["definition_chars"] <= definition_max
            assert 0 <= point["example_chars"] <= example_max
        lengths = [point["definition_chars"] for point in pairs]
        assert lengths == sorted(set(lengths)), "definition lengths ascend and are unique"
        capacities = [point["example_chars"] for point in pairs]
        assert all(later <= earlier for earlier, later in zip(capacities, capacities[1:])), (
            "a longer definition can never carry a longer example"
        )

    full = rows[0]
    assert full["curve"] == "full"
    for row in rows:
        assert row["curve"] == "full", row["band"]
        lengths = [point["definition_chars"] for point in row["pairs"]]
        assert lengths == list(range(1, row["definition_capacity_chars"] + 1)), (
            f"{row['band']} is measured at every integer definition length"
        )
        smallest = min(point["definition_chars"] + point["example_chars"] for point in row["pairs"])
        assert row["exact_min_paired_total"] == smallest, row["band"]

    note = document["note"].casefold()
    for phrase in ("physically carry", "do not choose the constants", "stated choice", "no ratio"):
        assert phrase in note, phrase
    assert "not a budget" in note
    assert "not a budget" in document["isolated_maxima"].casefold()
    assert "exact_min_paired_total" in note
    print(
        "capacity:",
        {
            row["band"]: (
                row["definition_capacity_chars"],
                row["example_capacity_chars"],
                len(row["pairs"]),
                row["exact_min_paired_total"],
            )
            for row in rows
        },
    )


# --------------------------------------------------------------------------- #
# Case 18: the grid reading is 2 columns by N rows, prose and parser alike (R-19)
# --------------------------------------------------------------------------- #


def test_grid_direction_prose_matches_parse_grid() -> None:
    """Every enum grid parses to (2, N) and both schema strings state that same order.

    ``parse_grid`` returns ``(columns, rows)`` with the column count fixed at 2, which is
    what the renderer builds on every page size. The schema's prose states the same order
    in numbers, so an edit to either artifact alone fails this case. No browser is
    launched: only the pure parser and the schema file are read.
    """
    renderer = _renderer()
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    grid = schema["properties"]["print"]["properties"]["grid"]
    strings = (schema["description"], grid["description"])
    for value in grid["enum"]:
        columns, rows = renderer.parse_grid(value)
        assert (columns, rows) == (2, int(value.split("x", 1)[1])), value
        for text in strings:
            assert f"{columns} columns by N rows" in text, (value, text)
            assert f"N x {columns}" in text, (value, text)
