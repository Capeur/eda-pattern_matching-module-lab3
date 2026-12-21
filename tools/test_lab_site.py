#!/usr/bin/env python3
"""Browser test of the BUILT site's lab (single-layer edge-pair, space — Lab 03), in English, French and Chinese.

It is the course's own platform/tools/single-layer-edge-pair/tests/test_lab_playwright.py (same learner actions,
same cases: every challenge passes when solved with the real controls, and never on page load, from the Reset to
starter preset, from the study reveal, after an edit made on the reveal, from a wrong pair, from a record without a
measurement, from missing or reversed records; the five pedagogy widgets — min_space slider + live flip badge, pair
trace table, match replay stepper, live rule checklist, keep-out/excluded forbidden zones — plus the purity
invariant: operating every widget leaves the challenge state byte-identical and does NOT count as a learner action)
run against docs/, docs/fr/ and docs/zh/. The actions use element ids and shape names, so they are identical in all
three languages; the per-language strings (button labels, widget texts, verdict words) are read from each built
lab's own strings module via node, so the test clicks exactly what the page declares. Pass/fail is read from the
status class, never from the status word, so it works in every language.

    python3 /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090      # from this repo's root, in another shell
    python3 tools/test_lab_site.py [--base http://127.0.0.1:8090] [--lang en|fr|zh|both] [--headed]

Also per language: html lang, no console error, failed request, HTTP error or request outside the site; the French
and Chinese labs show no English snippet (page, chrome, messages, widget texts); the lab page reads
localStorage["site-theme"] on load (the same key the site page and the lesson player use). Needs: pip install
playwright pillow && python3 -m playwright install chromium
"""
from __future__ import annotations

import argparse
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
ap.add_argument("--lang", choices=["en", "fr", "zh", "both"], default="both")
ap.add_argument("--headed", action="store_true")
args = ap.parse_args()
BASE = args.base.rstrip("/")
DOCS = (HERE / "docs").resolve()
TOOL = "single-layer-edge-pair"

# what the page says in each language (word-boundary matched, so FR "PASSE" does not trip "PASS")
LEFTOVER_EN = ["Skip to content", "Interactive tool", "Pick a challenge", "Reset workspace", "Show hint",
               "Hide hint", "Next challenge", "Stop checking", "Restart", "Challenges", "Pick one",
               "Load starter example", "Challenge armed", "Starter loaded", "Load a challenge with Start",
               "Not yet", "Graph", "Reference / metrics", "cleared", "Intro", "Practice", "Stretch",
               "Record marker", "Clear recorded markers", "Reset to starter", "Reveal golden",
               "Start", "Check", "Idle", "PASS", "measurer:", "recorded markers:", "picked:"]
LANGS = {
    "en": {"prefix": "", "html_lang": "en",
           "leftover": [], "present": ["Challenges", "Record marker"]},
    "fr": {"prefix": "fr/", "html_lang": "fr",
           "present": ["Défis", "Enregistrer le marqueur"],
           "leftover": LEFTOVER_EN},
    "zh": {"prefix": "zh/", "html_lang": "zh",
           "present": ["挑战", "记录标记"],
           "leftover": LEFTOVER_EN},
}


def lab_meta(docs_lang: Path) -> dict:
    """Challenge ids, instances and the page's own strings, read from the BUILT lab of this language via node."""
    tool = docs_lang / "tools" / TOOL
    code = (
        "const M = await import(process.argv[1]);"
        "const S = await import(process.argv[2]);"
        "console.log(JSON.stringify({"
        "ids: M.CHALLENGE_IDS,"
        "instances: Object.fromEntries(M.INSTANCE_IDS.map((id) => [id, M.INSTANCES[id].shapes.map((s) => s.id)])),"
        "challengeInstance: Object.fromEntries(M.CHALLENGES.map((c) => [c.id, c.instance])),"
        "strings: S.STRINGS}));"
    )
    proc = subprocess.run(
        ["node", "--input-type=module", "-e", code,
         (tool / f"{TOOL}-lab-model.js").as_uri(), (tool / f"{TOOL}-strings.js").as_uri()],
        capture_output=True, text=True, timeout=60,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"node meta failed: {proc.stderr[:1000]}")
    return json.loads(proc.stdout)


def fill(tpl: str, **kw) -> str:
    return re.sub(r"\{(\w+)\}", lambda m: str(kw.get(m.group(1), "")), tpl)


def leftover_found(words: list[str], text: str) -> list[str]:
    return [w for w in words if re.search(r"(?<![\w])" + re.escape(w) + r"(?![\w])", text)]


rows: list[tuple[str, str, str, bool]] = []


def record(lang: str, group: str, name: str, ok: bool, detail: str = ""):
    rows.append((lang, group, name + (f" ({detail})" if detail and not ok else ""), bool(ok)))


def run_lang(b, lang: str, T: dict) -> None:
    docs_lang = DOCS / T["prefix"]
    meta = lab_meta(docs_lang)
    CHALLENGES = meta["ids"]
    CH_INST = meta["challengeInstance"]
    INST_SHAPES = meta["instances"]
    S = meta["strings"][lang]          # the page's own strings, in this language
    BTN = S["buttons"]
    W = S["widgets"]
    url = f"{BASE}/{T['prefix']}tools/{TOOL}/index.html"

    pg = b.new_page(viewport={"width": 1400, "height": 3000})
    errors: list[str] = []
    pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("requestfailed", lambda r: errors.append(f"request failed {r.url}"))
    pg.on("response", lambda r: r.status >= 400 and errors.append(f"HTTP {r.status}: {r.url}"))
    pg.on("request", lambda r: not r.url.startswith((BASE, "data:", "blob:")) and errors.append(f"external: {r.url}"))
    pg.goto(url, wait_until="networkidle")
    pg.add_style_tag(content="html{scroll-behavior:auto!important}")
    pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)

    # ---------- helpers ----------
    def status_class() -> str:
        return pg.get_attribute("#lab-status", "class") or ""

    def passed() -> bool:
        return "pass" in status_class().split()

    def start(cid: str):
        pg.select_option("#lab-chal-sel", cid)
        pg.click("#lab-chal-start")

    def check():
        pg.click("#lab-chal-check")
        return passed()

    def state() -> dict:
        return pg.evaluate("() => window.__lab.state()")

    def btn(text: str):
        return pg.locator(f'button:text-is("{text}")')

    def pick(*ids: str):
        for i in ids:
            btn(i).click()

    def click_chip(cx: float, cy: float):
        pt = pg.evaluate(
            """([cx, cy]) => {
                const c = document.querySelector('.tool-layout canvas');
                const r = c.getBoundingClientRect();
                const st = window.__lab.state();
                const p = window.__lab.model.chipToCanvas(st.chip, cx, cy, c.clientWidth, c.clientHeight);
                return { px: p.px, py: p.py, x: r.left + p.px, y: r.top + p.py,
                         w: c.clientWidth, h: c.clientHeight };
            }""",
            [cx, cy],
        )
        assert 0 <= pt["px"] <= pt["w"] and 0 <= pt["py"] <= pt["h"], f"click outside canvas: {pt}"
        pg.mouse.click(pt["x"], pt["y"])

    def set_slider(v: int):
        pg.evaluate(
            """(v) => { const s = document.getElementById('limit-slider');
                       s.value = v; s.dispatchEvent(new Event('input')); }""",
            v,
        )
        pg.wait_for_timeout(150)

    # ---------- 0. page structure ----------
    record(lang, "page", "html lang attribute", pg.get_attribute("html", "lang") == T["html_lang"])
    opts = pg.eval_on_selector_all("#lab-chal-sel option", "els => els.map(e => e.value)")
    record(lang, "page", "the 10 model challenges are in the menu", opts == CHALLENGES, f"options={opts}")
    record(lang, "page", "Check is off until Start (page load)", pg.is_disabled("#lab-chal-check"))

    # ---------- 1. nothing passes on Start (preset); no crash on empty markers ----------
    for cid in CHALLENGES:
        start(cid)
        record(lang, "negative", f"start-no-pass:{cid}", not check(), status_class())

    # ---------- 2. mid-challenge "Reset to starter" preset never passes ----------
    for cid in CHALLENGES:
        start(cid)
        btn(BTN["reset"]).click()
        record(lang, "negative", f"preset-no-pass:{cid}", not check(), status_class())

    # ---------- 3. study reveal never passes (and taints the attempt) ----------
    for cid in CHALLENGES:
        start(cid)
        btn(BTN["reveal"]).click()
        st = state()
        record(lang, "negative", f"reveal-no-pass:{cid}", not check() and st["revealed"] is True,
               f"revealed={st['revealed']}")
    cid = "record-ab"
    start(cid)
    btn(BTN["reveal"]).click()
    metrics = pg.inner_text(".metrics-body")
    golden_prefix = S["metrics"]["goldenLine"].split("{list}")[0].strip()
    record(lang, "metrics", "reveal shows the golden line (study only)", golden_prefix in metrics,
           metrics.replace("\n", " | ")[:200])
    first_shape = INST_SHAPES[CH_INST[cid]][0]
    btn(first_shape).click()  # one edit after the reveal
    st = state()
    record(lang, "negative", "reveal-plus-edit-no-pass:record-ab",
           not check() and st["revealed"] is True and st["dirty"] is True,
           f"revealed={st['revealed']} dirty={st['dirty']}")

    # ---------- 4. positives ----------
    start("measure-ab")
    click_chip(3, 3)   # inside A, outside V (canvas click proves the mapping)
    click_chip(13, 3)  # inside B
    record(lang, "positive", "measure-ab (canvas clicks)", check(), status_class())

    start("measure-bd-pass")
    pick("B", "D")
    record(lang, "positive", "measure-bd-pass", check(), status_class())
    metrics = pg.inner_text(".metrics-body")
    record(lang, "metrics", "measure-bd-pass shows the gap-3 pass line",
           fill(S["metrics"]["measurement"]["pass"], a="B", b="D", gap=3, limit=2) in metrics,
           metrics.replace("\n", " | ")[:200])

    start("record-ab")
    pick("A", "B")
    btn(BTN["record"]).click()
    record(lang, "positive", "record-ab", check(), status_class())
    metrics = pg.inner_text(".metrics-body")
    record(lang, "metrics", "record-ab shows the recorded marker A-B v1 l2",
           fill(S["metrics"]["markers"], n=1, list="A–B (v1, l2)") in metrics,
           metrics.replace("\n", " | ")[:200])

    start("golden-all-pairs")
    pick("A", "B")
    btn(BTN["record"]).click()
    pick("B", "D")
    pick("A", "D")
    record(lang, "positive", "golden-all-pairs", check(), status_class())

    start("ytouch-not-neighbor")
    pick("P", "Q")
    record(lang, "positive", "ytouch-not-neighbor", check(), status_class())

    start("touching-violates")
    pick("P", "Q")
    btn(BTN["record"]).click()
    record(lang, "positive", "touching-violates", check(), status_class())

    start("equal-limit-passes")
    pick("E", "F")
    record(lang, "positive", "equal-limit-passes", check(), status_class())

    start("limit-flip")
    pick("A", "B")
    btn(BTN["record"]).click()
    pick("B", "D")
    btn(BTN["record"]).click()
    pick("A", "D")
    record(lang, "positive", "limit-flip", check(), status_class())

    start("multi-pair-order")
    pick("S1", "S2")
    btn(BTN["record"]).click()
    pick("S2", "S3")
    btn(BTN["record"]).click()
    record(lang, "positive", "multi-pair-order", check(), status_class())

    start("cross-layer-never")
    pick("A", "C")
    record(lang, "positive", "cross-layer-never", check(), status_class())

    # ---------- 5. specific negatives ----------
    start("measure-ab")
    pick("A", "D")
    record(lang, "negative", "wrong-pair:measure-ab", not check(), status_class())

    start("measure-bd-pass")
    pick("A", "B")
    record(lang, "negative", "violation-not-pass:measure-bd-pass", not check(), status_class())

    start("record-ab")
    pick("A", "B")  # measured but not recorded
    record(lang, "negative", "no-record:record-ab", not check(), status_class())

    start("record-ab")
    btn(BTN["record"]).click()  # record with no measurement
    record(lang, "negative", "record-without-measure:record-ab", not check(), status_class())

    start("golden-all-pairs")
    pick("A", "B")
    btn(BTN["record"]).click()  # only one pair measured
    record(lang, "negative", "partial-sweep:golden-all-pairs", not check(), status_class())

    start("ytouch-not-neighbor")
    pick("P")  # incomplete pick
    record(lang, "negative", "incomplete-pick:ytouch-not-neighbor", not check(), status_class())

    start("touching-violates")
    pick("P", "Q")  # measured but not recorded
    record(lang, "negative", "no-record:touching-violates", not check(), status_class())

    start("equal-limit-passes")
    pick("E")
    record(lang, "negative", "incomplete-pick:equal-limit-passes", not check(), status_class())

    start("limit-flip")
    pick("A", "B")
    btn(BTN["record"]).click()
    pick("B", "D")  # second violation not recorded
    record(lang, "negative", "missing-record:limit-flip", not check(), status_class())

    start("multi-pair-order")
    pick("S2", "S3")
    btn(BTN["record"]).click()
    pick("S1", "S2")
    btn(BTN["record"]).click()  # reversed order
    record(lang, "negative", "reversed-order:multi-pair-order", not check(), status_class())

    start("cross-layer-never")
    pick("A", "B")  # same-layer pair, no cross-layer attempt
    record(lang, "negative", "no-cross-attempt:cross-layer-never", not check(), status_class())

    # double record is refused (no duplicate markers)
    start("record-ab")
    pick("A", "B")
    btn(BTN["record"]).click()
    btn(BTN["record"]).click()
    st = state()
    record(lang, "negative", "record-twice-refused: exactly one marker kept",
           len(st["markers"]) == 1 and check(), f"markers={st['markers']}")

    # ---------- 6. pedagogy widgets ----------
    start("record-ab")  # clean canonical board

    # --- 6a. min_space trade-off slider + live flip badge ---
    record(lang, "widgets", "slider defaults to the rule limit 2",
           pg.inner_text("#limit-val") == fill(W["limit"]["value"], slider=2), pg.inner_text("#limit-val"))
    set_slider(4)
    badge = pg.inner_text("#limit-badge")
    line = pg.inner_text("#limit-slider-line")
    flip_txt = fill(W["limit"]["flipToViolation"], pair="B–D", gap=3, rule=2, slider=4)
    record(lang, "widgets", "slider 4 -> badge names the B-D flip (pass at 2 -> violation at 4)", flip_txt in badge, badge)
    record(lang, "widgets", "slider 4 -> slider line shows 2 markers",
           fill(W["limit"]["sliderLine"], slider=4, count=2, list="").split("—")[0].strip() in line, line)
    set_slider(1)
    badge = pg.inner_text("#limit-badge")
    flip_txt = fill(W["limit"]["flipToPass"], pair="A–B", gap=1, rule=2, slider=1)
    record(lang, "widgets", "slider 1 -> badge names the A-B flip (violation at 2 -> pass at 1)", flip_txt in badge, badge)
    pg.click("#limit-quick")
    pg.wait_for_timeout(150)
    badge = pg.inner_text("#limit-badge")
    record(lang, "widgets", "quick button restores the rule limit (no flips badge)",
           fill(W["limit"]["badgeSame"], rule=2, slider=2) in badge, badge)

    # --- 6b. pair trace table ---
    pg.click("#lab-trace summary")
    rows_t = pg.evaluate(
        """() => [...document.querySelectorAll('#trace-table tbody tr')].map(
               r => [...r.querySelectorAll('td')].map(td => td.textContent.trim()))"""
    )
    record(lang, "widgets", "trace table lists the 3 canonical M1 pairs in input order",
           [r[0] for r in rows_t] == ["A–B", "A–D", "B–D"], str(rows_t))
    record(lang, "widgets", "trace table rows show gap/limit/verdict (1/2/VIOLATION, 8/2/pass, 3/2/pass)",
           len(rows_t) == 3 and rows_t[0][2] == "1" and rows_t[0][4] == W["trace"]["verdicts"]["violation"]
           and rows_t[1][2] == "8" and rows_t[1][4] == W["trace"]["verdicts"]["pass"]
           and rows_t[2][2] == "3" and rows_t[2][4] == W["trace"]["verdicts"]["pass"],
           str(rows_t))
    start("touching-violates")
    pg.click("#lab-trace summary")
    rows_t = pg.evaluate(
        """() => [...document.querySelectorAll('#trace-table tbody tr')].map(
               r => [...r.querySelectorAll('td')].map(td => td.textContent.trim()))"""
    )
    record(lang, "widgets", "trace table on the touching instance shows P-Q gap 0 VIOLATION",
           len(rows_t) == 1 and rows_t[0][0] == "P–Q" and rows_t[0][2] == "0"
           and rows_t[0][4] == W["trace"]["verdicts"]["violation"], str(rows_t))
    start("record-ab")

    # --- 6c. match replay stepper ---
    label0 = pg.inner_text("#replay-label")
    record(lang, "widgets", "replay starts at step 0", fill(W["replay"]["step0"], n=3) == label0, label0)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    label1 = pg.inner_text("#replay-label")
    record(lang, "widgets", "replay step 1 processes pair A-B (gap 1 < 2 -> marker)",
           pg.evaluate("window.__lab.ui.replayStep") == 1
           and fill(W["replay"]["step"], k=1, n=3, a="A", b="B",
                    what=fill(W["replay"]["whatViolation"], gap=1, limit=2), m=1) == label1,
           label1)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    label3 = pg.inner_text("#replay-label")
    record(lang, "widgets", "replay step 3 processes pair B-D (pass), markers so far 1",
           pg.evaluate("window.__lab.ui.replayStep") == 3
           and fill(W["replay"]["step"], k=3, n=3, a="B", b="D",
                    what=fill(W["replay"]["whatPass"], gap=3, limit=2), m=1) == label3,
           label3)
    pg.click("#replay-prev")
    pg.wait_for_timeout(120)
    record(lang, "widgets", "replay Prev returns to step 2",
           pg.evaluate("window.__lab.ui.replayStep") == 2, pg.inner_text("#replay-label"))

    # --- 6d. live rule checklist ---
    start("golden-all-pairs")  # fresh canonical board, no measurement
    record(lang, "widgets", "checklist idle before any pick",
           pg.inner_text("#rule-idle") == W["rules"]["idle"], pg.inner_text("#rule-idle"))
    pick("A", "B")
    classes = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.className)")
    record(lang, "widgets", "checklist on A-B (violation): all four stages hold",
           len(classes) == 4 and all("ok" in c for c in classes), str(classes))
    pick("B", "D")
    classes = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.className)")
    record(lang, "widgets", "checklist on B-D (pass): LIMIT fails, the rest hold",
           len(classes) == 4 and "bad" in classes[3] and all("ok" in c for c in classes[:3]), str(classes))
    start("cross-layer-never")
    pick("A", "C")
    classes = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.className)")
    record(lang, "widgets", "checklist on A-C (off-layer): LAYER fails",
           len(classes) == 4 and "bad" in classes[0], str(classes))

    # --- 6e. forbidden zones (pixel-sampled on the canvas) ---
    start("record-ab")

    def sample_region(x0, y0, x1, y1, plain_rgb):
        return pg.evaluate(
            """([x0, y0, x1, y1, plain]) => {
                const c = document.querySelector('.tool-layout canvas');
                const r = c.getBoundingClientRect();
                const dpr = c.width / r.width;
                const st = window.__lab.state();
                const M = window.__lab.model;
                const a = M.chipToCanvas(st.chip, x0, y1, c.clientWidth, c.clientHeight);
                const b = M.chipToCanvas(st.chip, x1, y0, c.clientWidth, c.clientHeight);
                const g = c.getContext('2d');
                let n = 0, marked = 0;
                for (let x = Math.ceil(a.px * dpr) + 2; x < b.px * dpr - 2; x += 2)
                  for (let y = Math.ceil(a.py * dpr) + 2; y < b.py * dpr - 2; y += 2) {
                    const d = g.getImageData(x, y, 1, 1).data; n++;
                    if (Math.abs(d[0]-plain[0]) + Math.abs(d[1]-plain[1]) + Math.abs(d[2]-plain[2]) > 60) marked++;
                  }
                return { n, marked };
            }""",
            [x0, y0, x1, y1, plain_rgb],
        )

    BG = (247, 245, 240)  # the core's canvas background #f7f5f0
    z1 = sample_region(10.2, 5.15, 11.8, 5.85, BG)  # inside A's right keep-out band, above B
    record(lang, "widgets", "keep-out band along A's right edge is hatched (forbidden zone)",
           z1["n"] > 40 and z1["marked"] > z1["n"] * 0.08, str(z1))
    z2 = sample_region(16.3, 6.3, 17.7, 7.7, BG)  # inside D's left keep-out band
    record(lang, "widgets", "keep-out band along D's left edge is hatched",
           z2["n"] > 50 and z2["marked"] > z2["n"] * 0.08, str(z2))
    C_PLAIN = tuple(round(0.35 * c + 0.65 * b) for c, b in zip((188, 71, 73), BG))  # C's M2 fill over the bg
    z3 = sample_region(8.3, 9.3, 9.7, 10.7, C_PLAIN)  # inside C (M2, not on the rule layer)
    record(lang, "widgets", "shape C (not on M1) is hatched as excluded from pairing",
           z3["n"] > 50 and z3["marked"] > z3["n"] * 0.08, str(z3))

    # --- 6f. widget purity: widgets never touch the challenge state ---
    start("record-ab")
    st_before = state()
    set_slider(5)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    pg.click("#lab-trace summary")
    pick_nothing = state()
    record(lang, "widgets", "operating slider/stepper/table leaves the state byte-identical",
           pick_nothing == st_before, f"changed={pick_nothing != st_before}")
    s = check()
    st_after = state()
    record(lang, "widgets", "widget operations do not count as learner actions (Check fails, acted=false)",
           not s and st_after["acted"] is False, f"acted={st_after['acted']}")

    # replay auto-play button exists and advances (timer self-clears at the end)
    pg.click("#replay-play")
    pg.wait_for_timeout(1000)
    stepped = pg.evaluate("window.__lab.ui.replayStep")
    record(lang, "widgets", "replay Play auto-advances the stepper", stepped >= 1, f"replayStep={stepped}")
    pg.wait_for_timeout(2600)  # let the timer run to the end and self-clear

    # ---------- 7. the page's words, in this language ----------
    fr_title = pg.inner_text("#lab-limit h2")
    record(lang, "page", "limit widget title is in the page language",
           fr_title == fill(W["limit"]["title"], layer="M1"), fr_title)
    fr_trace = pg.inner_text("#lab-trace summary")
    record(lang, "page", "trace widget title is in the page language",
           fr_trace == fill(W["trace"]["title"], layer="M1"), fr_trace)
    record(lang, "page", "record button label is in the page language", btn(BTN["record"]).count() == 1)
    start("record-ab")
    pick("A", "B")
    btn(BTN["record"]).click()
    check()
    page_text = pg.inner_text("body")
    left = leftover_found(T["leftover"], page_text)
    record(lang, "page", "no English left in the non-English lab" if lang != "en" else "the English lab shows its English text",
           (not left) if lang != "en" else all(w in page_text for w in T["present"]),
           f"left={left}" if left else "")
    record(lang, "page", "no console error, no failed request, no HTTP error, 0 external requests", not errors,
           "; ".join(errors[:5]))
    pg.close()

    # ---------- 8. the lab page reads localStorage["site-theme"] on load (the site-wide key) ----------
    pg2 = b.new_page(viewport={"width": 1400, "height": 2000})
    pg2.add_init_script("try { localStorage.setItem('site-theme', 'dark'); } catch (e) {}")
    pg2.goto(url, wait_until="networkidle")
    pg2.wait_for_function("() => window.__lab !== undefined", timeout=10000)
    record(lang, "page", "the lab reads localStorage['site-theme'] on load (data-theme=dark)",
           pg2.evaluate("document.documentElement.dataset.theme || ''") == "dark",
           pg2.evaluate("document.documentElement.dataset.theme || ''"))
    pg2.close()


with sync_playwright() as p:
    b = p.chromium.launch(headless=not args.headed)
    for lang in (["en", "fr", "zh"] if args.lang == "both" else [args.lang]):
        run_lang(b, lang, LANGS[lang])
    b.close()

fails = 0
pos = sum(1 for _, g, _, _ in rows if g == "positive")
neg = sum(1 for _, g, _, _ in rows if g == "negative")
for lang, group, name, good in rows:
    print(f"{lang:3} {'ok  ' if good else 'FAIL'}  {group:<9} {name}")
    fails += not good
for lang in sorted({r[0] for r in rows}):
    mine = [r for r in rows if r[0] == lang]
    bad = sum(1 for r in mine if not r[3])
    print(f"\n[{lang}] {len(mine) - bad} ok, {bad} FAIL  ({sum(1 for r in mine if r[1] == 'positive')} positive, "
          f"{sum(1 for r in mine if r[1] == 'negative')} negative, the rest page, metrics and widgets)")
print(f"\n{len(rows) - fails} ok, {fails} FAIL in all")
sys.exit(1 if fails else 0)
