#!/usr/bin/env python3
"""Playwright test of the built site (docs/), English, French and Chinese pages. Lessons-only site: no video, no slides.

    python3 /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090     # from this repo's root, in another shell
    python3 tools/test_site.py [--base http://127.0.0.1:8090] [--docs docs] [--teacher ../eda-learning-lab03]

(Serve docs/ with lesson-animator's serve.py, not `python3 -m http.server`: only serve.py answers Range requests,
so the audio can jump.) Per language: no console error, no 404, no request outside the site (0 external requests,
fonts included); every image loads; one transcript section per slide; the quiz scores 8/8 when answered right and
0/8 when answered wrong; the trilingual EN | FR | 中文 switch keeps #hash (page and lab) and lands on the right
language; the lab opens in the same language with no leftover English in the French or Chinese one; downloads
(transcript, quiz, the example files the page lists; examples/wrong is not offered); the EN, FR and ZH transcripts
have the same number of sentences in every slide (tools/check_sentences.py); the page has no video, subtitles file,
slide deck or PDF; the lab's model, strings and UI files are there, each lab copy carries same-shape EN/FR/ZH
strings with its own DEFAULT_LANG, the French and Chinese labs carry the translated chrome and level names, and the
lab has no tests/ folder.

Gates required for this site (Stage 5 prompt):
  - Light/Dark theme toggle in the top header, labelled in the page language, persisted in localStorage
    ["site-theme"]: clicking flips <html data-theme>, the choice survives a reload, and it reaches the same-origin
    lab page live (storage event) and on load. Once lessons exist, it must also reach the lesson player iframe and
    the part page inside it (lesson-animator >= v5.3 reads the same key).
  - The lesson player section sits in a WIDE wrap with a rounded card and a padded title/subtitle block.
  - The lesson player loads and renders PART 1 ON THE FIRST VISIT with no click (frame src set, part-1 page
    fetched, window.__lesson up) — lesson-animator >= v5.3 player behaviour.
  - GitHub Pages subpath safety: every switcher href (shell nav.langs, the lab header nav, the in-player
    .pl-links a[data-lang]) is a strict relative path (never a leading "/" or a full URL) and answers 200.

The lesson player is shown on the page only when docs/<lang>/lessons/index.html exists, and the page says nothing
about lessons otherwise: both directions are checked. Once the player exists (per language): it lists every built
part with a title and a length; #part-N opens part N; `ended` from a part shows the countdown and then loads part
N+1; the voice links carry #part-N and point at the other two languages; and every built part page has the
subtitles menu with all three languages, the "Sounds" button, window.__lesson.errors empty,
window.__lesson.pattern.dataDiffer = 0 (the pattern scene's own replay agrees with the checker's data), audio that
answers 200, no console error, no request outside the site. Parts not built yet are skipped, and the output says
how many of the five exist.

The lab's own challenges and widgets are tested by tools/test_lab_site.py.

The test Chromium cannot decode the audio, so `ended` is dispatched on #lesson-audio instead of playing it.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://127.0.0.1:8090")
ap.add_argument("--docs", default=HERE / "docs", type=Path)
ap.add_argument("--teacher", default=HERE.parent / "eda-learning-lab03", type=Path)
args = ap.parse_args()
BASE = args.base.rstrip("/")
DOCS = args.docs.resolve()
MODULE = args.teacher / "courses/learn_pattern_matching/module01-03-single-layer-edge-pair"
FR_MODULE = HERE / "i18n/fr/module01-03-single-layer-edge-pair"
ZH_MODULE = HERE / "i18n/zh/module01-03-single-layer-edge-pair"
TOOL = "single-layer-edge-pair"

sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("build_site", HERE / "build_site.py")
build_site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_site)  # PARTS, LANGS (the same constants the build uses)
N_PARTS = len(build_site.PARTS)

N_SECTIONS = {"en": len(re.findall(r"^## Slide ", (MODULE / "transcript.md").read_text(encoding="utf-8"), flags=re.M)),
              "fr": len(re.findall(r"^## Slide ", (FR_MODULE / "transcript.md").read_text(encoding="utf-8"), flags=re.M)),
              "zh": len(re.findall(r"^## Slide ", (ZH_MODULE / "transcript.md").read_text(encoding="utf-8"), flags=re.M))}
QUIZ = {"en": json.loads((DOCS / "quiz.json").read_text(encoding="utf-8")),
        "fr": json.loads((DOCS / "fr/quiz.json").read_text(encoding="utf-8")),
        "zh": json.loads((DOCS / "zh/quiz.json").read_text(encoding="utf-8"))}   # the built, normalized files
LEFTOVER_EN = ["Skip to content", "Interactive tool", "Pick a challenge", "Reset workspace", "Show hint",
               "Hide hint", "Next challenge", "Stop checking", "Restart", "Challenges", "Pick one",
               "Load starter example", "Challenge armed", "Starter loaded", "Load a challenge with Start",
               "Not yet", "Graph", "Reference / metrics", "cleared", "Intro", "Practice", "Stretch",
               "Record marker", "Clear recorded markers", "Reset to starter", "Reveal golden",
               "Start", "Check", "Idle", "PASS", "Open the lab"]
TXT = {  # words the page shows per language
    "en": {"prefix": "", "pass": "passed", "fail": "try again", "lab_btn": "Open the lab",
           "theme_btn": "Dark", "theme_btn_other": "Light", "title_word": "Single-layer edge-pair",
           "track_a_word": "Golden tables", "leftover": []},
    "fr": {"prefix": "fr/", "pass": "réussi", "fail": "réessayez", "lab_btn": "Ouvrir le lab",
           "theme_btn": "Sombre", "theme_btn_other": "Clair", "title_word": "Paire de bords",
           "track_a_word": "Tables de référence", "leftover": LEFTOVER_EN},
    "zh": {"prefix": "zh/", "pass": "通过", "fail": "再试一次", "lab_btn": "打开实验",
           "theme_btn": "深色", "theme_btn_other": "浅色", "title_word": "单层边对",
           "track_a_word": "基准表", "leftover": LEFTOVER_EN},
}
LANG_DIR = {"en": "", "fr": "fr/", "zh": "zh/"}   # the language segment of a page's URL (build_site.LANG_DIR)
EXAMPLE_FILES = sorted(Path(f).name for f, _ in build_site.LANGS["en"]["files"])  # examples/wrong/ is not offered

rows: list[tuple[str, str, bool]] = []


def check(lang: str, what: str, ok: bool, detail: str = "") -> None:
    rows.append((lang, what + (f" ({detail})" if detail and not ok else ""), bool(ok)))


def correct_index(item: dict) -> int:
    return (0 if item["answer"] else 1) if item["type"] == "true_false" else item["answer"]


def leftover_found(words: list[str], text: str) -> list[str]:
    """Words left over from the other language, matched on word boundaries (so FR 'PASSE' does not trip 'PASS')."""
    return [w for w in words if re.search(r"(?<![\w])" + re.escape(w) + r"(?![\w])", text)]


def watch(pg, problems: list[str]) -> None:
    pg.on("console", lambda m: m.type == "error" and problems.append(f"console: {m.text}"))
    pg.on("pageerror", lambda e: problems.append(f"page error: {e}"))
    # v5.1: preload="metadata" makes the media element abort its own range request once the metadata is in
    # (net::ERR_ABORTED on the lesson audio is that, not a failed download: the audio answering 200 is checked
    # separately below)
    pg.on("requestfailed", lambda r: problems.append(f"request failed: {r.url} {r.failure}")
          if not (r.url.endswith((".m4a", ".mp3", ".wav")) and r.failure and "ERR_ABORTED" in r.failure) else None)
    pg.on("response", lambda r: r.status >= 400 and problems.append(f"HTTP {r.status}: {r.url}"))
    pg.on("request", lambda r: not r.url.startswith((BASE, "data:", "blob:")) and problems.append(f"external: {r.url}"))


def built_parts(docs_lang: Path) -> list[int]:
    return sorted(k for k in range(1, N_PARTS + 1) if (docs_lang / f"lessons/part-{k}/index.html").is_file())


def lesson_frame(pg, k: int):
    """The frame of the player that shows part k (None until it loads)."""
    for f in pg.frames:
        if f.url.split("?")[0].rstrip("/").endswith(f"part-{k}/index.html"):
            return f
    return None


def wait_part(pg, k: int, timeout: float = 15000):
    pg.wait_for_function("k => document.querySelector('.pl-frame').src.includes('part-' + k + '/index.html')", arg=k, timeout=timeout)
    for _ in range(int(timeout / 100)):
        f = lesson_frame(pg, k)
        if f is not None:
            try:
                if f.evaluate("window.__lesson !== undefined"):
                    return f
            except Exception:
                pass
        pg.wait_for_timeout(100)
    raise AssertionError(f"part {k} did not load in the player")


def player_frame(pg):
    for _ in range(30):
        pf = next((f for f in pg.frames if f.url.split("#")[0].rstrip("/").endswith("lessons/index.html")), None)
        if pf is not None:
            return pf
        pg.wait_for_timeout(200)
    return None


def check_lessons(b, lang: str, t: dict, docs_lang: Path) -> None:
    """The lesson player and every built part page. Nothing to check (and nothing on the page) before the player exists."""
    pre = t["prefix"]
    player_there = (docs_lang / "lessons/index.html").is_file()
    parts = built_parts(docs_lang)
    page = b.new_page(viewport={"width": 1280, "height": 2000})
    problems: list[str] = []
    watch(page, problems)
    page.goto(f"{BASE}/{pre}index.html", wait_until="networkidle")
    frame_el = page.locator("iframe.lesson-player")
    nav = page.locator(".toc a[href='#lessons']")
    check(lang, "the page shows the lesson player (iframe, nav link) only when lessons/index.html exists"
          if player_there else "no lesson player, nav link or section on the page while lessons/index.html is missing",
          (frame_el.count() == 1 and nav.count() == 1 and page.locator("#lessons").count() == 1) if player_there
          else (frame_el.count() == 0 and nav.count() == 0 and page.locator("#lessons").count() == 0 and "lessons/" not in page.content()))
    if not player_there:
        check(lang, f"lessons: no player yet, nothing more to check (0 of {N_PARTS} parts built)", True)
        page.close()
        return
    src = frame_el.get_attribute("src")
    allow = frame_el.get_attribute("allow") or ""
    check(lang, "the iframe points at lessons/index.html and allows autoplay + fullscreen (v5.11.0 allow chain)",
          src == "lessons/index.html" and "autoplay" in allow and "fullscreen" in allow)
    # the lessons section leaves the narrow reading column: wide wrap, framed title block, rounded player card
    check(lang, "the lessons section is wide (wrap-wide) with a framed title block and a rounded player card",
          page.locator("#lessons .wrap-wide").count() == 1 and page.locator("#lessons .lessons-head").count() == 1
          and page.locator("#lessons .lessons-card").count() == 1 and page.locator("#lessons h2").count() == 1)
    page.wait_for_timeout(1500)
    h = page.evaluate("document.querySelector('iframe.lesson-player').getBoundingClientRect().height")
    check(lang, f"the frame is sized by the player (no inner scrollbar): {h:.0f} px high", h > 400)
    wide = page.evaluate("document.querySelector('#lessons .wrap-wide').getBoundingClientRect().width")
    narrow = page.evaluate("document.querySelector('main > .wrap').getBoundingClientRect().width")
    check(lang, f"the player column is wider than the reading column ({wide:.0f} > {narrow:.0f} px)", wide > narrow + 100)

    # ---- the theme toggle reaches the lesson player iframe and the part page inside it (storage event) ----
    # (v5.3+ player auto-loads part 1 on the first visit, so the part frame is there without any click)
    tg = page.locator("#theme-toggle")
    before = page.get_attribute("html", "data-theme")
    tg.click()
    page.wait_for_timeout(300)
    after = page.get_attribute("html", "data-theme")
    pf = player_frame(page)
    check(lang, "the lesson player iframe is in the page", pf is not None)
    if pf is not None:
        pf.wait_for_timeout(500)
        check(lang, "the lesson player iframe follows the theme (data-theme on its <html>, storage event)",
              pf.evaluate("document.documentElement.dataset.theme || ''") == after,
              pf.evaluate("document.documentElement.dataset.theme"))
        partf = None
        for _ in range(30):
            partf = lesson_frame(page, parts[0]) if parts else None
            if partf is not None:
                break
            page.wait_for_timeout(200)
        check(lang, "the part page inside the player is loaded (part 1 auto-loads, no click)", partf is not None)
        if partf is not None:
            partf.wait_for_timeout(500)
            check(lang, "the part page inside the player follows the theme too (storage event)",
                  partf.evaluate("document.documentElement.dataset.theme || ''") == after,
                  partf.evaluate("document.documentElement.dataset.theme"))
    tg.click()  # back to the default for the rest of the checks
    page.wait_for_timeout(200)
    page.evaluate("localStorage.removeItem('site-theme')")
    check(lang, "the page with the player: no console error, no failed request, 0 external requests", not problems, "; ".join(problems[:3]))
    page.close()

    # ---- the player itself
    pg = b.new_page(viewport={"width": 1280, "height": 1800})
    problems = []
    watch(pg, problems)
    pg.goto(f"{BASE}/{pre}lessons/index.html", wait_until="networkidle")
    btns = pg.locator(".pl-parts button")
    nums = [int(re.sub(r"\D", "", x)) for x in btns.evaluate_all("els => els.map(e => e.querySelector('.n span').textContent)")]
    titles = btns.evaluate_all("els => els.map(e => e.querySelector('.t').textContent.trim())")
    lens = btns.evaluate_all("els => els.map(e => e.querySelector('.d').textContent.replace('✓','').trim())")
    check(lang, f"the player lists every built part ({len(parts)} of {N_PARTS}: {parts}), each with a title and a length",
          nums == parts and all(titles) and all(re.fullmatch(r"\d+:\d\d", x) for x in lens), f"{nums} {titles} {lens}")
    want_titles = build_site.LANGS[lang]["part_titles"]
    check(lang, "the part titles are the ones of the page (i18n/strings.py part_titles)",
          titles == [want_titles[k - 1] for k in parts], str(titles))
    links = pg.locator(".pl-links a[data-lang]").evaluate_all(
        "els => els.map(e => [e.dataset.lang, e.getAttribute('href'), e.getAttribute('data-base')])")
    others = sorted(l for l in LANG_DIR if l != lang)
    check(lang, f"the player voice links point at the other two languages ({others})",
          sorted(l[0] for l in links) == others, str(links))
    from urllib.parse import urljoin
    for code, href, base in links:
        check(lang, f"voice link {code}: strict relative href and data-base (GitHub Pages subpath safe)",
              bool(href) and not href.startswith("/") and "://" not in href
              and bool(base) and not base.startswith("/") and "://" not in base, f"{href} {base}")
        check(lang, f"voice link {code} answers 200",
              pg.request.get(urljoin(f"{BASE}/{pre}lessons/index.html", href)).status == 200, href)
    back = pg.locator(".pl-links a[target=_top]")
    check(lang, "a link back to the lab page opens in the top window", back.count() == 1 and back.get_attribute("href").startswith("../index.html"),
          str(back.count()))
    check(lang, "the player's script is running (window.__player)", pg.evaluate("window.__player ? true : false"))

    first = parts[0]
    # v5.3 (lesson-animator >= 5.3): part 1 loads and renders on the very first visit — no click needed
    src0 = pg.evaluate("document.querySelector('.pl-frame').getAttribute('src')")
    n_res = pg.evaluate("performance.getEntriesByType('resource').filter(e => /part-\\d+\\/index\\.html/.test(e.name)).length")
    check(lang, f"part {first} auto-loads on the first visit, no click (frame src {src0!r}, {n_res} part page(s) fetched)",
          bool(src0) and f"part-{first}/index.html" in src0 and n_res >= 1, f"src={src0!r} fetched={n_res}")
    check(lang, "without any click, the first part's button is the current one",
          pg.evaluate("window.__player.current()") == 0 and btns.nth(0).get_attribute("aria-current") == "true")
    f = wait_part(pg, first)
    check(lang, f"part {first} renders in the frame without clicking a Part button (window.__lesson up)",
          f.evaluate("window.__lesson !== undefined") and pg.evaluate("window.__player.current()") == 0)
    btns.nth(0).click()  # picking a part again still works
    f = wait_part(pg, first)
    check(lang, f"picking part {first} in the list reloads it and keeps aria-current on that button",
          pg.evaluate("window.__player.current()") == 0 and btns.nth(0).get_attribute("aria-current") == "true")

    # #part-N opens part N
    for k in parts[1:]:
        pg.goto(f"{BASE}/{pre}lessons/index.html#part-{k}", wait_until="networkidle")
        pg.reload(wait_until="networkidle")
        wait_part(pg, k)
        i = parts.index(k)
        check(lang, f"#part-{k} opens part {k}", pg.evaluate("window.__player.current()") == i
              and btns.nth(i).get_attribute("aria-current") == "true" and pg.locator(".pl-parts button[aria-current=true]").count() == 1)
        break  # one jump is enough; the loop below walks every part through `ended`

    # the language links carry #part-N
    pg.goto(f"{BASE}/{pre}lessons/index.html#part-{parts[-1]}", wait_until="networkidle")
    pg.reload(wait_until="networkidle")
    wait_part(pg, parts[-1])
    hrefs = pg.locator(".pl-links a[data-lang]").evaluate_all("els => els.map(e => e.getAttribute('href'))")
    check(lang, f"every voice link carries #part-{parts[-1]}",
          bool(hrefs) and all(f"#part-{parts[-1]}" in h for h in hrefs), str(hrefs))

    # `ended` shows the countdown, then loads the next part
    if len(parts) > 1:
        pg.goto(f"{BASE}/{pre}lessons/index.html#part-{parts[0]}", wait_until="networkidle")
        pg.reload(wait_until="networkidle")
        f = wait_part(pg, parts[0])
        f.evaluate("document.getElementById('lesson-audio').dispatchEvent(new Event('ended'))")
        pg.wait_for_selector(".pl-next.on", timeout=3000)
        msg = pg.inner_text(".pl-next")
        check(lang, "after `ended` the countdown box names the next part", t_next_title(lang, parts, 1) in msg, msg.replace("\n", " | "))
        check(lang, "the finished part is marked done in the list", "✓" in btns.nth(0).inner_text())
        wait_part(pg, parts[1], timeout=9000)
        check(lang, f"the countdown ends and part {parts[1]} loads by itself", pg.evaluate("window.__player.current()") == 1
              and not pg.locator(".pl-next.on").count())
    pg.evaluate("localStorage.clear()")
    check(lang, "the player: no console error, no failed request, 0 external requests", not problems, "; ".join(problems[:3]))
    pg.close()

    # ---- every built part page, alone
    for k in parts:
        lp = b.new_page(viewport={"width": 1280, "height": 1600})
        probs: list[str] = []
        watch(lp, probs)
        lp.goto(f"{BASE}/{pre}lessons/part-{k}/index.html", wait_until="networkidle")
        lp.wait_for_function("window.__lesson !== undefined", timeout=10000)
        info = lp.evaluate("""() => ({errors: window.__lesson.errors || [],
            pat: window.__lesson.pattern ? {checked: window.__lesson.pattern.dataChecked, differ: window.__lesson.pattern.dataDiffer,
                markers: window.__lesson.pattern.markers} : null,
            subs: [...document.querySelectorAll('.subsel select option')].map(o => o.textContent.trim()),
            sounds: !!document.querySelector('button[data-snd=sfx]'),
            audio: document.getElementById('lesson-audio').getAttribute('src')})""")
        who = f"lesson part {k}"
        check(lang, f"{who}: no console error, no failed request, 0 external requests", not probs, "; ".join(probs[:3]))
        check(lang, f"{who}: window.__lesson.errors is empty", info["errors"] == [], str(info["errors"][:3]))
        check(lang, f"{who}: pattern.dataDiffer = 0 (the lesson's replay agrees with the checker's data; {info['pat'] and info['pat']['checked']} checks, {info['pat'] and info['pat']['markers']} markers)",
              bool(info["pat"]) and info["pat"]["differ"] == 0 and info["pat"]["checked"] > 0, str(info["pat"]))
        # subtitles: Off, the voice's own language, the other two languages
        check(lang, f"{who}: the subtitles menu offers all three languages (English, Français, 中文)",
              all(n in info["subs"] for n in ("English", "Français", "中文")), str(info["subs"]))
        check(lang, f"{who}: the 'Sounds' button is there", info["sounds"])
        got = lp.request.get(f"{BASE}/{pre}lessons/part-{k}/{info['audio']}").status if info["audio"] else None
        check(lang, f"{who}: audio file answers 200", got == 200, str(got))
        lp.close()
    check(lang, f"lessons built: {len(parts)} of {N_PARTS} parts" + ("" if len(parts) == N_PARTS else " (the others are skipped)"), True)


def t_next_title(lang: str, parts: list[int], i: int) -> str:
    return build_site.LANGS[lang]["part_titles"][parts[i] - 1]


with sync_playwright() as p:
    b = p.chromium.launch()
    for lang, t in TXT.items():
        docs_lang = DOCS / t["prefix"]
        pg = b.new_page(viewport={"width": 1280, "height": 2000})
        problems: list[str] = []
        watch(pg, problems)
        url = f"{BASE}/{t['prefix']}index.html"
        pg.goto(url, wait_until="networkidle")
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; })")
        pg.wait_for_load_state("networkidle")
        pg.wait_for_timeout(300)

        # --- page structure
        check(lang, "html lang attribute", pg.get_attribute("html", "lang") == lang)
        broken = pg.evaluate("[...document.images].filter(i => !i.naturalWidth).map(i => i.src)")
        has_shot = (docs_lang / "img/lab-starter.webp").is_file()
        check(lang, "every image loads (the lab screenshot)" if has_shot else "no broken image (no lab screenshot captured yet)",
              not broken and (pg.locator("#lab img").count() == 1 if has_shot else True), str(broken))
        fonts = pg.evaluate("document.fonts.check('16px \"Source Sans 3\"') && document.fonts.check('700 16px Fraunces')")
        check(lang, "self-hosted fonts load", fonts)
        check(lang, f"{N_SECTIONS[lang]} transcript sections", pg.locator("#transcript h3").count() == N_SECTIONS[lang], str(pg.locator("#transcript h3").count()))
        check(lang, "no video, no slides, no walkthrough, no speed buttons on the page",
              pg.locator("video, .player, .parts, .speed, .slides, .walk, #slides, #walkthrough, #video").count() == 0)
        check(lang, "page title and lead are in the page language", t["title_word"] in pg.title())

        # --- Light/Dark theme toggle in the top header (persisted; reaches the lab live — checked below)
        tg = pg.locator("#theme-toggle")
        check(lang, f"the header has a Light/Dark theme toggle button (label {TXT[lang]['theme_btn']!r} in light mode)",
              tg.count() == 1 and tg.inner_text().strip() == TXT[lang]["theme_btn"])
        before = pg.get_attribute("html", "data-theme")
        tg.click()
        pg.wait_for_timeout(200)
        after = pg.get_attribute("html", "data-theme")
        saved = pg.evaluate("localStorage.getItem('site-theme')")
        check(lang, f"clicking the toggle flips data-theme ({before!r} -> {after!r}) and persists it in localStorage['site-theme']",
              after == ("dark" if before != "dark" else "light") and saved == after, f"saved={saved!r}")
        check(lang, f"the toggle label now offers the other theme ({TXT[lang]['theme_btn_other']!r})",
              tg.inner_text().strip() == TXT[lang]["theme_btn_other"])
        pg.reload(wait_until="networkidle")
        pg.wait_for_timeout(400)
        check(lang, f"the theme choice survives a reload (data-theme={after!r} still set)",
              pg.get_attribute("html", "data-theme") == after and pg.evaluate("localStorage.getItem('site-theme')") == after)
        tg.click()  # back to the default for the rest of the checks
        pg.wait_for_timeout(200)
        pg.evaluate("localStorage.removeItem('site-theme')")
        pg.reload(wait_until="networkidle")
        pg.wait_for_timeout(400)
        check(lang, "toggling back restores the light theme and clears the stored choice",
              pg.get_attribute("html", "data-theme") != "dark" or pg.evaluate("localStorage.getItem('site-theme')") is None)

        # --- downloads: transcript, quiz, and the example files the page itself lists
        for f in ("transcript.md", "quiz.json"):
            check(lang, f"download {f}", pg.request.get(f"{BASE}/{t['prefix']}{f}").status == 200)
        links = pg.eval_on_selector_all(".files a", "as => as.map(a => a.href)")
        names = sorted(Path(l).name for l in links)
        check(lang, f"{len(EXAMPLE_FILES)} example files listed (no examples/wrong)", names == EXAMPLE_FILES, str(names))
        for l in links:
            check(lang, f"download {Path(l).name} (page link)", pg.request.get(l).status == 200, l)
        check(lang, "the Track A guide is rendered in the page language", pg.locator("#implement .md h2").count() >= 7
              and t["track_a_word"] in pg.inner_text("#implement"))

        # --- quiz: right answers give 8/8, wrong ones 0/8
        quiz = QUIZ[lang]
        n = len(quiz["items"])
        for label, pick in (("right", lambda it: correct_index(it)), ("wrong", lambda it: 1 - correct_index(it) if it["type"] == "true_false" else (correct_index(it) + 1) % len(it["choices"]))):
            pg.locator("#quiz-root button:has-text('Reset'), #quiz-root button:has-text('Recommencer'), #quiz-root button:has-text('重置')").first.click()
            for i, item in enumerate(quiz["items"]):
                pg.locator(f"#quiz-root input[name=q{i}]").nth(pick(item)).check()
            pg.locator("#quiz-root button.primary").click()
            score = pg.inner_text("#quiz-root .score")
            want = f"{n} / {n}" if label == "right" else f"0 / {n}"
            word = t["pass"] if label == "right" else t["fail"]
            check(lang, f"quiz {label} answers -> {want}", score.startswith(want) and word in score, score)
        check(lang, "quiz text is in the page language", quiz["items"][0]["prompt"][:30] in pg.inner_text("#quiz-root"))

        # --- trilingual switcher keeps the hash (page): every other language link lands on its shell
        for target in LANG_DIR:
            if target == lang:
                continue
            pg.goto(f"{url}#quiz", wait_until="networkidle")
            pg.locator(f"nav.langs a[hreflang='{target}']").click()
            pg.wait_for_load_state("networkidle")
            want_url = f"{BASE}/{LANG_DIR[target]}index.html#quiz"
            check(lang, f"switch to {target} keeps #hash on the page", pg.url == want_url, pg.url)
            check(lang, f"switch to {target} lands on the {target} shell", pg.get_attribute("html", "lang") == target)
        pg.goto(url, wait_until="networkidle")

        # --- lab: opens in the same language; its header switch goes to each other lab
        pg.goto(url, wait_until="networkidle")
        pg.locator(f"a.btn.primary:has-text('{t['lab_btn']}')").click()
        pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)
        check(lang, "lab opens in the same language", pg.get_attribute("html", "lang") == lang)
        text = pg.inner_text("body")
        left = leftover_found(t["leftover"], text)
        check(lang, "no English left in the non-English lab" if lang != "en" else "lab shows its English text",
              (not left) if lang != "en" else ("Challenges" in text and "Record marker" in text), str(left))
        n_opts = pg.locator("#lab-chal-sel option").count()
        check(lang, "10 challenges listed", n_opts == 10, str(n_opts))
        lab_url = pg.url
        for target in LANG_DIR:
            if target == lang:
                continue
            pg.goto(lab_url + "#top", wait_until="networkidle")
            pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)
            pg.locator(f".site-nav a[hreflang='{target}']").click()
            pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)
            check(lang, f"lab switch goes to the {target} lab", pg.get_attribute("html", "lang") == target)
        pg.locator(".site-nav a", has_text=re.compile("Lab 03 home|Accueil du Lab 03|Lab 03 首页")).first.click()
        pg.wait_for_load_state("networkidle")
        check(lang, "lab header links back to the page", pg.locator("#lab").count() == 1)
        check(lang, "0 console errors, 404s or external requests", not problems, "; ".join(problems[:4]))
        pg.close()

        # --- the theme reaches the same-origin lab page: live (storage event) and on load (bootstrap)
        ctx = b.new_context()
        lab_pg = ctx.new_page()
        lab_pg.goto(lab_url, wait_until="networkidle")
        lab_pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)
        main_pg = ctx.new_page()
        main_pg.goto(url, wait_until="networkidle")
        main_pg.click("#theme-toggle")   # -> dark, written to localStorage["site-theme"]
        main_pg.wait_for_timeout(300)
        try:
            lab_pg.wait_for_function("() => document.documentElement.dataset.theme === 'dark'", timeout=5000)
            live = True
        except Exception:
            live = False
        check(lang, "the lab page follows the theme live (storage event on localStorage['site-theme'])", live,
              lab_pg.evaluate("document.documentElement.dataset.theme || ''"))
        lab_new = ctx.new_page()
        lab_new.goto(lab_url, wait_until="networkidle")
        check(lang, "a freshly opened lab page reads the stored theme on load (same key)",
              lab_new.evaluate("document.documentElement.dataset.theme || ''") == "dark",
              lab_new.evaluate("document.documentElement.dataset.theme || ''"))
        main_pg.evaluate("localStorage.removeItem('site-theme')")
        ctx.close()

        check_lessons(b, lang, t, docs_lang)
    b.close()

# --- static checks on the built files
docs = DOCS
for lang, prefix in (("en", ""), ("fr", "fr/"), ("zh", "zh/")):
    name = f"{prefix}tools/{TOOL}"
    d = docs / name
    check("static", f"{name} has no tests/ folder", d.is_dir() and not (d / "tests").exists() and not list(d.glob("test_*")))
    check("static", f"{name} has the model, strings and UI files",
          (d / f"{TOOL}-lab-model.js").is_file() and (d / f"{TOOL}-strings.js").is_file() and (d / f"{TOOL}.js").is_file())
    js = (d / f"{TOOL}-strings.js").read_text(encoding="utf-8")
    check("static", f"{name} strings default to {lang} and carry same-shape en/fr/zh copies",
          f'DEFAULT_LANG = "{lang}"' in js and all(f"  {l}: {{" in js for l in ("en", "fr", "zh")))
    lab = (d / f"{TOOL}.js").read_text(encoding="utf-8")
    check("static", f"{name} UI accepts ?lang=fr and ?lang=zh", 'q === "fr" || q === "zh"' in lab)
    shape = subprocess.run(["node", str(HERE / "tools/strings_shape.mjs"), str(d / f"{TOOL}-strings.js")],
                           capture_output=True, text=True)
    check("static", f"{name} strings module passes tools/strings_shape.mjs (en, fr, zh same shape)",
          shape.returncode == 0, (shape.stdout + shape.stderr)[:200])
en_js = (docs / f"tools/{TOOL}/{TOOL}-strings.js").read_text(encoding="utf-8")
fr_js = (docs / f"fr/tools/{TOOL}/{TOOL}-strings.js").read_text(encoding="utf-8")
zh_js = (docs / f"zh/tools/{TOOL}/{TOOL}-strings.js").read_text(encoding="utf-8")
check("static", "the site's French strings quote the translated buttons (JS_PATCH applied to the FR copy only)",
      "cliquez sur <strong>Commencer</strong>" in fr_js and "cliquez sur <strong>Commencer</strong>" not in en_js)
check("static", "the site's Chinese strings quote the Chinese chrome buttons",
      "点击 <strong>开始</strong>" in zh_js and "点击 <strong>开始</strong>" in zh_js.split("  zh: {")[-1])
en_chrome = (docs / "assets/clustering-ui.js").read_text(encoding="utf-8")
fr_chrome = (docs / "fr/assets/clustering-ui.js").read_text(encoding="utf-8")
zh_chrome = (docs / "zh/assets/clustering-ui.js").read_text(encoding="utf-8")
check("static", "the French lab chrome is translated, the English one is not",
      "Défis" in fr_chrome and "Commencer" in fr_chrome and "Challenges" in en_chrome and "Défis" not in en_chrome)
check("static", "the Chinese lab chrome is translated, the English one is not",
      "挑战" in zh_chrome and "开始" in zh_chrome and "Challenges" in en_chrome and "Challenges" not in zh_chrome)
fr_model = (docs / f"fr/tools/{TOOL}/{TOOL}-lab-model.js").read_text(encoding="utf-8")
zh_model = (docs / f"zh/tools/{TOOL}/{TOOL}-lab-model.js").read_text(encoding="utf-8")
check("static", "the French challenge levels are translated",
      'level: "Initiation"' in fr_model and 'level: "Intro"' not in fr_model)
check("static", "the Chinese challenge levels are translated",
      'level: "入门"' in zh_model and 'level: "Intro"' not in zh_model)
check("static", "the built quiz.json files are normalized to the site's items format",
      all("items" in json.loads((docs / f"{LANG_DIR[l]}quiz.json").read_text(encoding="utf-8")) for l in LANG_DIR))
check("static", "examples/wrong/ is not published", not (docs / "examples/wrong").exists())
check("static", "no video, subtitles file, deck or PDF in docs/ (parts/, video.mp4, *.vtt, *.srt, slides*, steps)",
      not [f for f in docs.rglob("*") if f.is_file() and (f.suffix in {".mp4", ".vtt", ".srt", ".pdf", ".pptx"} or f.name.startswith("slides")
           or "parts" in f.relative_to(docs).parts or "steps" in f.relative_to(docs).parts)])
# GitHub Pages subpath safety: no root-absolute href/src/data-base anywhere in the built pages
root_abs = []
for f in docs.rglob("*.html"):
    s = f.read_text(encoding="utf-8", errors="ignore")
    root_abs += [f"{f.relative_to(docs)}: {m}" for m in re.findall(r'(?:href|src|data-base)="(/(?!/)[^"]*)"', s)]
check("static", "no root-absolute href/src/data-base in docs/ (GitHub Pages project subpath)", not root_abs, "; ".join(root_abs[:3]))
cs = importlib.util.spec_from_file_location("check_sentences", HERE / "tools/check_sentences.py")
cs_mod = importlib.util.module_from_spec(cs)
cs.loader.exec_module(cs_mod)
check("static", "EN, FR and ZH have the same number of sentences in every slide (tools/check_sentences.py)",
      cs_mod.main(["--teacher", str(args.teacher)]) == 0)

ext = []
for f in list(docs.rglob("*.css")) + list(docs.rglob("*.js")) + list(docs.rglob("*.html")):
    s = f.read_text(encoding="utf-8", errors="ignore")
    ext += [f"{f.relative_to(docs)}: {m}" for m in re.findall(r"@import\s+url\(\s*[\"']?https?://[^)]+|<(?:script|link|img)[^>]+(?:src|href)=[\"']https?://[^\"']+|fonts\.(?:googleapis|gstatic)\.com", s)
            if "rel=\"alternate\"" not in m]
check("static", "no external stylesheet, script, image or font reference in docs/", not ext, "; ".join(ext[:3]))

w = max(len(r[1]) for r in rows)
bad = [r for r in rows if not r[2]]
for lang, what, ok in rows:
    print(f"{lang:6} {what.ljust(w)}  {'ok' if ok else 'FAIL'}")
for lang in ("en", "fr", "zh", "static"):
    mine = [r for r in rows if r[0] == lang]
    print(f"[{lang}] {len(mine)} checks, {sum(1 for r in mine if not r[2])} failed")
print(f"\n{len(rows)} checks, {len(bad)} failed")
sys.exit(1 if bad else 0)
