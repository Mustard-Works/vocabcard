"""Template contract tests for the v0.4.0 duplex sheet (slice OPR.0.4.0.1).

Each case fills ``templates/card_sheet.html`` and ``templates/styles.css`` directly —
this module never imports ``render_duplex.py`` — and loads the result in the cached
Chromium at print media, wrapped in the same minimal document skeleton the renderer
builds. Every case name contains ``template`` so ``uv run pytest -k template``
selects this slice's contract.
"""

from __future__ import annotations

import html
import os
import re
import shutil
import string
import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, sync_playwright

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
