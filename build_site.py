#!/usr/bin/env python3
"""Build the trilingual (English / French / Chinese) Lab 03 GitHub Pages site (single-layer edge-pair, pattern matching) into docs/.

    docs/            English page + English lab
    docs/fr/         French page + French lab (language switch on every page)
    docs/zh/         Chinese page + Chinese lab

This is a lessons-only site: there is no slide video, no video parts, no subtitles file, no slide deck. The media are
the animated lessons of the lesson-animator (docs/lessons/, docs/fr/lessons/, docs/zh/lessons/, one player with all
five parts per language), built by that skill, not here. They survive a rebuild, and the page shows the player (an
iframe) only when docs/<lang>/lessons/index.html exists, so the site builds before the first lesson is made.

Every shell and every lab page carries the EN | FR | 中文 switcher (nav.langs / the lab header nav) that rewrites the
URL language segment to the same page/lab and keeps the Light/Dark theme (localStorage["site-theme"]).

Sources
    English: your eda-learning clone (with the Lab 03 upgrade applied)
        courses/learn_pattern_matching/module01-03-single-layer-edge-pair/   transcript, EXAMPLES.md, quiz.json, examples/
        platform/tools/single-layer-edge-pair/                                interactive browser lab (tests/ is not copied)
    French: this repo
        i18n/fr/module01-03-single-layer-edge-pair/transcript.md              French narration (same sentences as the English one)
        i18n/fr/EXAMPLES.md, quiz.json                                         Track A guide and quiz
        i18n/fr/lab_strings.py                                                French text for the lab page, the shared challenge
                                                                              chrome, the model's level names, and the button-name
                                                                              references inside the lab's own French strings
    Chinese: this repo
        i18n/zh/module01-03-single-layer-edge-pair/transcript.md              Chinese narration (same sentences)
        i18n/zh/EXAMPLES.md, quiz.json                                         Track A guide and quiz
        i18n/zh/lab_strings.py                                                Chinese text for the lab page and the shared chrome
        i18n/zh/lab_strings_zh.json                                           the ZH copy of the lab's own strings module
    All languages:
        i18n/strings.py                                     page text in the three languages
        site_src/img/lab-<lang>.png                         the lab screenshot (tools/capture_lab.py)

The lab's strings module (single-layer-edge-pair-strings.js) carries its English and French copies in one file
(STRINGS.en / STRINGS.fr, from the clone). build_site.py injects the site-owned ZH copy (i18n/zh/lab_strings_zh.json)
into every language copy, so each built copy holds STRINGS.en / .fr / .zh with the same shape (checked on every build
by tools/strings_shape.mjs), and patches DEFAULT_LANG to the page's language, so no second strings file can drift.

The module's quiz.json keeps the course generator's format ("questions"); the site's quiz.js reads "items". The build
normalizes one into the other (normalize_quiz) and publishes the normalized file, so the clone is never edited.

The EN, FR and ZH transcripts must have the same number of sentences in every slide: tools/check_sentences.py runs
first and stops the build when they differ.

Usage (from this repo's root):
    python3 build_site.py --repo ../eda-learning-lab03

Needs: python3, node (to check the lab's strings module), and `pip install markdown pillow`.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "site_src"
FR_ROOT = HERE / "i18n/fr"
FR_MODULE = FR_ROOT / "module01-03-single-layer-edge-pair"
ZH_ROOT = HERE / "i18n/zh"
ZH_MODULE = ZH_ROOT / "module01-03-single-layer-edge-pair"
MODULE_REL = Path("courses/learn_pattern_matching/module01-03-single-layer-edge-pair")
TOOL_REL = Path("platform/tools/single-layer-edge-pair")
TOOL = "single-layer-edge-pair"
STRINGS_JS = "single-layer-edge-pair-strings.js"   # every word of the lab; EN, FR and ZH live in this one file
ASSET_REL = Path("platform/assets")
LANG_DIR = {"en": "", "fr": "fr/", "zh": "zh/"}   # the language segment of a page's URL
LANG_LABEL = {"en": "EN", "fr": "FR", "zh": "中文"}

# The five lessons, as (first slide, last slide) of transcript.md (slides = narration sections; no PDF in this lab).
# Titles: i18n/strings.py (part_titles); the lessons themselves are in lessons/part-N/storyboard.json (Stage 5b).
PARTS = [(1, 5), (6, 11), (12, 17), (18, 23), (24, 29)]

sys.path.insert(0, str(HERE / "i18n"))
from strings import LANGS  # noqa: E402


FONTS = [  # self-hosted (fonts.googleapis.com is blocked or very slow in some regions)
    ("Source Sans 3", 400, "source-sans-3-latin-400-normal.woff2"),
    ("Source Sans 3", 600, "source-sans-3-latin-600-normal.woff2"),
    ("Source Sans 3", 700, "source-sans-3-latin-700-normal.woff2"),
    ("Fraunces", 500, "fraunces-latin-500-normal.woff2"),
    ("Fraunces", 700, "fraunces-latin-700-normal.woff2"),
    ("IBM Plex Mono", 400, "ibm-plex-mono-latin-400-normal.woff2"),
    ("IBM Plex Mono", 500, "ibm-plex-mono-latin-500-normal.woff2"),
]
GOOGLE_FONTS = re.compile(r'@import url\("https://fonts\.googleapis\.com[^)]*\);\s*')


def fontface_css(prefix: str) -> str:
    """@font-face rules pointing at docs/fonts/ (prefix = path from the CSS file)."""
    return "".join(
        f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:swap;'
        f'src:url("{prefix}{f}") format("woff2");}}\n'
        for fam, w, f in FONTS
    )


def webp(src: Path, dest: Path, width: int, quality: int = 82) -> None:
    """Resized WebP copy for fast page loads (the full PNG stays available)."""
    from PIL import Image

    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "WEBP", quality=quality, method=6)


def die(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- lessons (built by the lesson-animator)

def lessons_ready(out: Path) -> bool:
    """The player of the lessons (docs/lessons/index.html, docs/fr/lessons/index.html) was built."""
    return (out / "lessons" / "index.html").is_file()


def lessons_html(t: dict, out: Path) -> tuple[str, str]:
    """(nav link, section) for the lesson player: both empty until the player exists. The section sits in a
    wide wrap (out of the narrow reading column) with a framed title block above the rounded player card."""
    if not lessons_ready(out):
        return "", ""
    nav = f'<a href="#lessons">{t["nav_lessons"]}</a>'
    section = (
        '<section id="lessons">\n'
        '    <div class="wrap wrap-wide">\n'
        '      <div class="card lessons-head">\n'
        f'        <h2>{t["lessons_h2"]}</h2>\n'
        f'        <p>{t["lessons_intro"]}</p>\n'
        '      </div>\n'
        '      <div class="card lessons-card">\n'
        f'        <iframe class="lesson-player" src="lessons/index.html" title="{esc(t["lessons_title"])}" allow="autoplay; fullscreen; screen-wake-lock" allowfullscreen '
        'style="width:100%;border:0;min-height:700px"></iframe>\n'
        '      </div>\n'
        '      <script>\n'
        'addEventListener("message", (e) => { const f = document.querySelector(".lesson-player");\n'
        '  if (f && e.source === f.contentWindow && e.data && e.data.lessonPlayer && e.data.ev === "height"\n'
        '      && !document.documentElement.classList.contains("pseudo-fs")\n'
        '      && !matchMedia("(orientation: landscape) and (max-height: 500px)").matches) f.style.height = e.data.h + 16 + "px"; });\n'
        '      </script>\n'
        '    </div>\n'
        '  </section>')
    return nav, section


# ---------------------------------------------------------------- browser lab

def copy_lab(repo: Path, out: Path, t: dict, lang: str) -> None:
    tool, assets = repo / TOOL_REL, repo / ASSET_REL
    dest_tool, dest_assets = out / "tools" / TOOL, out / "assets"
    dest_tool.mkdir(parents=True, exist_ok=True)
    dest_assets.mkdir(parents=True, exist_ok=True)
    for f in tool.iterdir():  # files only: tests/ (Playwright + model checks) stays in the course repo
        if f.is_file():
            shutil.copy2(f, dest_tool / f.name)
    assert not (dest_tool / "tests").exists()

    # Shared course assets the lab imports (follow the import graph).
    needed, todo = {"site.css", "tools-shared.css", "clustering-lab.css"}, []
    for f in tool.glob("*.js"):
        todo += re.findall(r'from\s+"\.\./\.\./assets/([^"]+)"', f.read_text(encoding="utf-8"))
    while todo:
        name = todo.pop()
        if name in needed:
            continue
        needed.add(name)
        todo += re.findall(r'from\s+"\./([^"]+)"', (assets / name).read_text(encoding="utf-8"))
    for name in sorted(needed):
        shutil.copy2(assets / name, dest_assets / name)
        if name.endswith(".css"):
            css = (dest_assets / name).read_text(encoding="utf-8")
            if GOOGLE_FONTS.search(css):
                # the CSS lives in docs/<lang>/assets/, the fonts in docs/fonts/ (one more level for fr/zh)
                fonts_prefix = "../fonts/" if lang == "en" else "../../fonts/"
                css = fontface_css(fonts_prefix) + GOOGLE_FONTS.sub("", css)
                (dest_assets / name).write_text(css, encoding="utf-8")

    # Standalone header with the trilingual language switch (platform nav/search are not deployed here).
    # Each lab copy lives at docs/<lang>/tools/<tool>/index.html; the links are strict relative paths from this page
    # (GitHub Pages serves the site under a project subpath, so root-absolute hrefs 404 there).
    docs_root = out if lang == "en" else out.parent
    here = (out / "tools" / TOOL).resolve()
    lab_href = {l: Path(os.path.relpath(docs_root / LANG_DIR[l] / "tools" / TOOL / "index.html", here)).as_posix()
                for l in LANG_DIR}
    langs_nav = "".join(
        f'<a href="{lab_href[l]}" hreflang="{l}" lang="{l}"{" class=\"is-active\"" if l == lang else ""}>'
        f'{LANG_LABEL[l]}</a>'
        for l in ("en", "fr", "zh"))
    page = (dest_tool / "index.html").read_text(encoding="utf-8")
    page = re.sub(r'\s*<script src="\.\./\.\./assets/site\.js"></script>', "", page)
    page = re.sub(
        r'<header class="site-header">.*?</header>',
        '<header class="site-header">\n    <div class="site-header-inner">\n'
        f'      <p class="brand"><a href="../../index.html">{t["lab_brand"]}</a></p>\n'
        '      <nav class="site-nav" aria-label="Site">\n'
        f'        <a href="../../index.html">{t["lab_nav_home"]}</a>\n'
        f'        <a href="../../index.html#lessons">{t["lab_nav_lessons"]}</a>\n'
        f'        {langs_nav}\n'
        '      </nav>\n    </div>\n  </header>',
        page,
        flags=re.S,
    )
    page = re.sub(r'<footer class="site-footer">.*?</footer>',
                  f'<footer class="site-footer">{t["lab_footer"]}</footer>', page, flags=re.S)
    # Light/Dark theme, synced with the site page and the lesson player: the same localStorage key
    # ("site-theme") drives <html data-theme> here; the dark overrides below restyle the lab chrome (the
    # canvas stays the light "paper" the checker's colour test samples). platform/assets/ is not edited.
    theme = (
        '<script>\n'
        'try { var __t = localStorage.getItem("site-theme"); if (__t === "dark" || __t === "light") document.documentElement.dataset.theme = __t; } catch (e) {}\n'
        'window.addEventListener("storage", function (e) { if (e.key === "site-theme") document.documentElement.dataset.theme = (e.newValue === "dark" || e.newValue === "light") ? e.newValue : ""; });\n'
        '</script>\n'
        '<style>\n'
        ':root[data-theme="dark"] { color-scheme: dark; --bg: #12100c; --bg-deep: #1b1915; --surface: #1b1915; --surface2: #26231d;\n'
        '  --ink: #ece7dc; --muted: #a8a294; --accent: #4ec3ae; --accent-hover: #6fd4c1; --accent-soft: #1d3a34; --line: #37332b;\n'
        '  --ok: #5fce93; --ok-bg: #16301f; --err: #ef8f8f; --err-bg: #3a1f1f; --shadow: 0 10px 30px rgba(0,0,0,.35); }\n'
        ':root[data-theme="dark"] body { background: var(--bg); color: var(--ink); }\n'
        ':root[data-theme="dark"] .site-header, :root[data-theme="dark"] .panel, :root[data-theme="dark"] .starter-note,\n'
        ':root[data-theme="dark"] .challenge, :root[data-theme="dark"] .metrics-pre, :root[data-theme="dark"] .site-footer { background: var(--surface); color: var(--ink); border-color: var(--line); }\n'
        ':root[data-theme="dark"] .btn { background: var(--surface2); color: var(--ink); border-color: var(--line); }\n'
        ':root[data-theme="dark"] .btn-primary { background: var(--accent); border-color: var(--accent); color: #10201c; }\n'
        ':root[data-theme="dark"] input, :root[data-theme="dark"] select { background: var(--surface2); color: var(--ink); border-color: var(--line); }\n'
        ':root[data-theme="dark"] .challenge-status.pass { color: var(--ok); } :root[data-theme="dark"] .challenge-status.fail { color: var(--err); }\n'
        '</style>\n'
    )
    page = page.replace("</head>", theme + "</head>")
    (dest_tool / "index.html").write_text(page, encoding="utf-8")
    # Mobile-first UI upgrade (2026-12-22): inject lab-mobile.css into the built lab page.
    # UI/CSS only — zero TTS, zero model/string changes. Reproducible on every build.
    _mob = SRC / "lab-mobile.css"
    if _mob.is_file():
        _p = dest_tool / "index.html"
        _t = _p.read_text(encoding="utf-8")
        if "lab-mobile-css" not in _t:
            _t = _t.replace("</head>", '<style id="lab-mobile-css">\n' + _mob.read_text(encoding="utf-8") + "\n</style>\n</head>")
            _p.write_text(_t, encoding="utf-8")


def translate_lab(out: Path, lang: str) -> None:
    """Apply i18n/<lang>/lab_strings.py to the lab copy of this language (fr, zh): exact (file, English snippet,
    translation) replacements for the lab page (index.html), the shared challenge chrome (assets/clustering-ui.js)
    and the model's challenge level names. If a snippet is no longer found (the lab changed in eda-learning), the
    build stops, so a half-translated lab is never published. Paths are relative to the language's docs/ dir.
    Challenge ids, CSS classes, shape names and numbers stay as they are."""
    root = FR_ROOT if lang == "fr" else ZH_ROOT
    table = load_module(root / "lab_strings.py", f"lab_strings_{lang}")
    missing = []
    files: dict[str, str] = {}
    for rel, en, other in table.STRINGS:
        path = out / rel
        text = files.get(rel) or path.read_text(encoding="utf-8")
        if en not in text:
            missing.append(f"{rel}: {en[:70]}")
            continue
        files[rel] = text.replace(en, other)
    if missing:
        die(f"{lang} lab strings not found (the lab changed in eda-learning?). Update i18n/{lang}/lab_strings.py:\n  "
            + "\n  ".join(missing))
    for rel, text in files.items():
        (out / rel).write_text(text, encoding="utf-8")


def patch_lab_strings(out: Path, lang: str) -> None:
    """The lab's own strings module: one file carries STRINGS.en and STRINGS.fr (from the clone). Inject the
    site-owned ZH copy (i18n/zh/lab_strings_zh.json) so every built copy holds en/fr/zh with the same shape
    (tools/strings_shape.mjs checks all three), and patch DEFAULT_LANG to this page's language. The lab UI file
    (single-layer-edge-pair.js) also learns ?lang=fr|zh. Finally apply the language's JS_PATCH (the clone's
    translated texts quote the English chrome buttons; the site translates the chrome, so the site's copy quotes
    the translated buttons). The clone's files are never edited."""
    root = FR_ROOT if lang == "fr" else ZH_ROOT
    table = load_module(root / "lab_strings.py", f"lab_strings_{lang}") if lang != "en" else None
    strings_js = out / "tools" / TOOL / STRINGS_JS
    lab_js = out / "tools" / TOOL / f"{TOOL}.js"
    if not shutil.which("node"):
        die("node is needed to check the lab's strings module")
    text = strings_js.read_text(encoding="utf-8")
    if f'export const DEFAULT_LANG = "{lang}";' not in text:
        en = 'export const DEFAULT_LANG = "en";'
        if en not in text:
            die(f"{lang} strings-module patch not found (the lab changed in eda-learning?): {en[:70]}")
        text = text.replace(en, f'export const DEFAULT_LANG = "{lang}";')
    # inject the ZH copy just before the closing brace of STRINGS (the file ends with "};\n")
    zh = json.loads((ZH_ROOT / "lab_strings_zh.json").read_text(encoding="utf-8"))
    i = text.rfind("\n};")
    if i == -1 or "  zh: " in text:
        die(f"{STRINGS_JS} does not end with the expected STRINGS closing brace")
    text = text[:i] + "\n  zh: " + json.dumps(zh, ensure_ascii=False, indent=2) + ",\n};" + text[i + 3:]
    if table:
        for en, other in table.JS_PATCH:
            if en not in text:
                die(f"{lang} strings-module patch not found (the lab changed in eda-learning?): {en[:70]}")
            text = text.replace(en, other)
    strings_js.write_text(text, encoding="utf-8")
    # the lab UI: accept ?lang=fr and ?lang=zh (DEFAULT_LANG covers the page's own language)
    lab = lab_js.read_text(encoding="utf-8")
    en = 'const LANG = new URLSearchParams(location.search).get("lang") === "fr" ? "fr" : DEFAULT_LANG;'
    if en not in lab:
        die(f"{lang} lab UI patch not found (the lab changed in eda-learning?): {en[:70]}")
    lab = lab.replace(en, 'const q = new URLSearchParams(location.search).get("lang");\n'
                           'const LANG = q === "fr" || q === "zh" ? q : DEFAULT_LANG;')
    lab_js.write_text(lab, encoding="utf-8")
    check = subprocess.run(["node", str(HERE / "tools/strings_shape.mjs"), str(strings_js)], capture_output=True, text=True)
    if check.returncode:
        die(f"{STRINGS_JS} does not hold same-shape EN, FR and ZH copies (the lab changed in eda-learning?):\n"
            f"{check.stdout}{check.stderr}")


# ---------------------------------------------------------------- page

def render_markdown(path: Path) -> str:
    import markdown

    return markdown.markdown(path.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])


def transcript_html(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    parts = []
    for title, body in re.findall(r"^## Slide \d+ — (.+?)\n(.*?)(?=^## Slide |\Z)", text, flags=re.S | re.M):
        body = re.sub(r"```.*?```", "", body, flags=re.S)
        body = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        paras = [p.strip() for p in body.split("\n\n") if p.strip()]
        parts.append(f"<h3>{esc(title)}</h3>" + "".join(f"<p>{esc(p)}</p>" for p in paras))
    return "\n".join(parts)


def normalize_quiz(raw: dict, lang: str) -> dict:
    """The module's quiz.json keeps the course generator's format ("questions": [{id, question, choices, answer,
    explain}]); the site's quiz.js reads "items": [{id, type, prompt, choices, answer, explain}]. Convert one into
    the other here, so the clone is never edited and both language files stay in the generator's format."""
    if "items" in raw:
        return raw
    items = []
    for q in raw.get("questions", []):
        items.append({
            "id": q["id"],
            "type": q.get("type", "multiple_choice"),
            "prompt": q.get("prompt", q.get("question", "")),
            "choices": q["choices"],
            "answer": q["answer"],
            "explain": q.get("explain", ""),
        })
    return {
        "id": raw.get("module", raw.get("id", "")),
        "title": raw.get("title", f"Lab 03 quiz ({lang})"),
        "passing_score": raw.get("passing_score", 0.67),
        "items": items,
    }


def check_sentences(repo: Path) -> None:
    """EN, FR and ZH have the same number of sentences in every slide (the subtitles of one language sit over the
    voice of another, sentence by sentence). Stops the build when they differ."""
    cs = load_module(HERE / "tools/check_sentences.py", "check_sentences")
    if cs.main(["--teacher", str(repo)]):
        die("the EN, FR and ZH transcripts do not have the same sentences per slide (see above)")


def build_language(repo: Path, out: Path, lang: str, base: str) -> dict:
    """Build one language into `out`. `base` is the path from `out` to the shared docs/ root."""
    t = LANGS[lang]
    en_module = repo / MODULE_REL
    if lang == "en":
        transcript, examples_md, quiz_path = en_module / "transcript.md", en_module / "EXAMPLES.md", en_module / "quiz.json"
    elif lang == "fr":
        transcript, examples_md, quiz_path = FR_MODULE / "transcript.md", FR_ROOT / "EXAMPLES.md", FR_ROOT / "quiz.json"
    else:
        transcript, examples_md, quiz_path = ZH_MODULE / "transcript.md", ZH_ROOT / "EXAMPLES.md", ZH_ROOT / "quiz.json"

    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(transcript, out / "transcript.md")
    quiz = normalize_quiz(json.loads(quiz_path.read_text(encoding="utf-8")), lang)
    (out / "quiz.json").write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Lab screenshot (tools/capture_lab.py makes site_src/img/lab-<lang>.png from the built lab).
    lab_img = ""
    shot = SRC / "img" / f"lab-{lang}.png"
    if shot.is_file():
        (out / "img").mkdir(exist_ok=True)
        shutil.copy2(shot, out / "img" / "lab-starter.png")
        webp(shot, out / "img" / "lab-starter.webp", 1100)
        lab_img = (f'<a href="tools/{TOOL}/index.html"><img src="img/lab-starter.webp" loading="lazy" '
                   f'alt="{esc(t["lab_img_alt"])}"></a>')

    # Browser lab (the fr and zh copies are translated; every copy gets the trilingual strings module).
    copy_lab(repo, out, t, lang)
    if lang != "en":
        translate_lab(out, lang)
    patch_lab_strings(out, lang)

    # Trilingual switcher: EN | FR | 中文, strict relative hrefs from this page (GitHub Pages subpath safe).
    langs_nav = (f'<nav class="langs" aria-label="{t["langs_label"]}">' + "".join(
        f'<a href="{base}{LANG_DIR[l]}index.html" hreflang="{l}" lang="{l}"'
        f'{" class=\"on\"" if l == lang else ""}>{LANG_LABEL[l]}</a>' for l in ("en", "fr", "zh")) + "</nav>")

    nav_lessons, lessons = lessons_html(t, out)
    files = "\n".join(f'<a href="{base}{f}" download><code>{Path(f).name}</code><small>{esc(d)}</small></a>'
                      for f, d in t["files"])
    fill = {k: v for k, v in t.items() if isinstance(v, str)}
    fill.update({
        "base": base,
        "LANGS_NAV": langs_nav,
        "quiz_intro": t["quiz_intro"].format(n=len(quiz["items"])),
        "NAV_LESSONS": nav_lessons, "LESSONS": lessons, "LAB_IMG": lab_img,
        "LAB_ITEMS": "\n".join(f"<li>{esc(x)}</li>" for x in t["lab_items"]),
        "QUIZ_JSON": json.dumps(quiz, ensure_ascii=False).replace("</", "<\\/"),
        "EXAMPLES_HTML": render_markdown(examples_md),
        "EXAMPLE_FILES": files,
        "TRANSCRIPT": transcript_html(transcript),
    })
    page = (SRC / "index.html.tmpl").read_text(encoding="utf-8")
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m.group(1)] if m.group(1) in fill else die(f"no text for {{{{{m.group(1)}}}}}"), page)
    (out / "index.html").write_text(page, encoding="utf-8")
    return {"lessons": lessons_ready(out), "image": bool(lab_img)}


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True, type=Path, help="path to your eda-learning clone")
    ap.add_argument("--out", default=HERE / "docs", type=Path, help="output folder (default: docs/)")
    args = ap.parse_args()
    repo = args.repo.expanduser().resolve()
    if not (repo / MODULE_REL / "transcript.md").is_file() or not (repo / TOOL_REL / "index.html").is_file():
        die(f"{repo} does not look like eda-learning with the Lab 03 upgrade applied")
    check_sentences(repo)

    out = args.out.resolve()
    # Built lessons (docs/lessons, docs/fr/lessons, docs/zh/lessons) are not made by this script: keep them across
    # the rebuild.
    keep = HERE / ".cache/lessons-keep"   # (a crashed run leaves them here: the next run puts them back)
    for rel in ("lessons", "fr/lessons", "zh/lessons"):
        if (out / rel).is_dir():
            shutil.rmtree(keep / rel, ignore_errors=True)
            (keep / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(out / rel), str(keep / rel))
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    shutil.copytree(SRC / "fonts", out / "fonts")
    (out / "page.css").write_text(fontface_css("fonts/") + (SRC / "page.css").read_text(encoding="utf-8"), encoding="utf-8")
    shutil.copy2(SRC / "quiz.js", out / "quiz.js")
    (out / "examples").mkdir()
    for f, _ in LANGS["en"]["files"]:  # code files are shared by both languages
        shutil.copy2(repo / MODULE_REL / f, out / f)

    for rel in ("lessons", "fr/lessons", "zh/lessons"):  # back before the pages are built: they look for the lesson folders
        if (keep / rel).is_dir():
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(keep / rel), str(out / rel))
    report = {"en": build_language(repo, out, "en", ""),
              "fr": build_language(repo, out / "fr", "fr", "../"),
              "zh": build_language(repo, out / "zh", "zh", "../")}
    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file()) / 1e6
    for lang, r in report.items():
        print(f"[{lang}] lesson player: {'yes' if r['lessons'] else 'not built yet (section hidden)'}, lab screenshot: {'yes' if r['image'] else 'no'}")
    print(f"Built {out} ({size:.1f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
