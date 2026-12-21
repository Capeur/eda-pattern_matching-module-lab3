# Lab 03 — Single-layer edge-pair (space) · Pattern matching for EDA

Trilingual (English / French / Chinese) lessons-only GitHub Pages site for **Lab 03** of the
[EDA Algorithms Platform](https://github.com/yongfu-li/eda-learning) pattern matching course
(`learn_pattern_matching`, `module01-03-single-layer-edge-pair`): the `min_space` rule between two shapes on the
same layer — measure the gap between facing edges, compare it with the layer's limit, record a marker when the gap
is under it.

- `docs/` — the built site (English page + lab, `docs/fr/` the French one, `docs/zh/` the Chinese one). Published with GitHub Pages on
  `main` / `/docs`.
- No slide video, no video parts, no slide deck: the media are the **animated lessons** of the
  [lesson-animator](~/.vibe/skills/lesson-animator) (v5.9 `pattern` scene), built into
  `docs/lessons/`, `docs/fr/lessons/` and `docs/zh/lessons/` (one player per language, five parts). The landing page shows the player in a wide
  rounded card only once `docs/<lang>/lessons/index.html` exists, and Part 1 loads on the first visit with no click
  (lesson-animator >= v5.3 player).
- **Light/Dark theme toggle** in the top header, persisted in `localStorage["site-theme"]` and synced live into
  the same-origin lesson player, lesson pages and lab via the `storage` event (lesson-animator >= v5.3 reads the
  same key).
- **Trilingual switcher** `EN | FR | 中文` on every shell, lab page and lesson player: it rewrites the URL language
  segment to the same page/lab/lesson, keeps the `#hash`, and the theme survives because it lives in
  `localStorage["site-theme"]`. All links are strict relative paths (GitHub Pages project-subpath safe).
- Chinese is a full layer, not subtitles only: ZH shell, ZH lab (same-shape `STRINGS.zh`), ZH voice
  (`zh-CN-YunxiNeural`) and ZH lesson pages. The ZH transcript still carries the machine-translation notice —
  a native reader should review it before publishing.

## Layout

```text
build_site.py                     the builder (see its docstring for the sources)
i18n/strings.py                   page text, EN + FR + ZH (incl. the theme toggle labels and part_titles)
i18n/fr/module01-03-.../transcript.md   French narration (same sentences as the English one)
i18n/fr/EXAMPLES.md, quiz.json    French Track A guide and quiz (generator's "questions" format)
i18n/fr/lab_strings.py            French text for the lab page, the shared chrome, the model's levels,
                                  and the button-name patches inside the lab's own French strings
i18n/zh/module01-03-.../transcript.md   Chinese narration (same sentences; native-reader review pending)
i18n/zh/EXAMPLES.md, quiz.json    Chinese Track A guide and quiz
i18n/zh/lab_strings.py            Chinese text for the lab page and the shared chrome
i18n/zh/lab_strings_zh.json       the ZH copy of the lab's own strings module (injected by the build)
site_src/                         page template, styles, self-hosted fonts, quiz.js, lab screenshots
tools/check_sentences.py          EN = FR = ZH sentence count per slide (runs first in the build)
tools/strings_shape.mjs           same-shape check of the lab strings module's EN, FR and ZH copies
tools/test_site.py                Playwright test of the built site (pages, theme toggle, lessons), EN + FR + ZH
tools/test_lab_site.py            Playwright test of the built lab's challenges and widgets, EN + FR + ZH
tools/capture_lab.py              lab screenshot for the landing page
lessons/part-N/                   lesson storyboards (built into docs/{,fr/,zh/}lessons/part-N)
```

## Build, test, preview

```bash
P=/home/capeur/eda-venv/bin/python
$P build_site.py --repo ../eda-learning-lab03          # sentence check runs first; stops on a mismatch
python3 /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090 &   # Range-capable server
$P tools/test_site.py && $P tools/test_lab_site.py      # read all three language lines of each
kill %1                                                 # stop serve.py
```

The teacher clone (`../eda-learning-lab03`) is read-only for this repo: the module's quiz.json keeps the course
generator's `questions` format and the build normalizes it to the site's `items` format; the lab's strings module
carries its EN and FR copies in one file, and the build injects the site-owned ZH copy
(`i18n/zh/lab_strings_zh.json`) into every built copy, patches `DEFAULT_LANG` to the page's language, and checks
the three copies have the same shape (`tools/strings_shape.mjs`).

## Status

All stages done (Stage 6 hand-off, 2026-12-21; ZH layer completed in this pass): EN/FR/ZH pages, trilingual
sentence-checked transcripts (EN = FR = ZH, 142 sentences), the browser lab in all three languages (same-shape
`STRINGS.en/.fr/.zh`, 0/N anti-gaming in every language), theme toggle, the trilingual switcher on every shell,
lab page and player, and the five animated lessons in all three voices (EN/FR/ZH, word-exact timings, cross-language
subtitles, one player per language). Tests green: `tools/test_site.py` **324 checks 0 failed** (en 99, fr 99,
zh 99, static 27), `tools/test_lab_site.py` **261 ok 0 FAIL** (en/fr/zh 87 each: 10 positive, 43 negative
anti-gaming each), `check_lesson.py` **0 errors, 0 warnings** on all 15 built part pages. See `WHAT_CHANGED.md`
and `ai-workflow/README.md`; the stage-by-stage record is at `../../tools/lab03-notes/UPGRADE_NOTES.md`.
