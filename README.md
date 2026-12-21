# Lab 03 — Single-layer edge-pair (space) · Pattern matching for EDA

Bilingual (English / French) lessons-only GitHub Pages site for **Lab 03** of the
[EDA Algorithms Platform](https://github.com/yongfu-li/eda-learning) pattern matching course
(`learn_pattern_matching`, `module01-03-single-layer-edge-pair`): the `min_space` rule between two shapes on the
same layer — measure the gap between facing edges, compare it with the layer's limit, record a marker when the gap
is under it.

- `docs/` — the built site (English page + lab, `docs/fr/` the French one). Published with GitHub Pages on
  `main` / `/docs`.
- No slide video, no video parts, no slide deck: the media are the **animated lessons** of the
  [lesson-animator](~/.vibe/skills/lesson-animator) (v5.9 `pattern` scene), built in Stage 5b into
  `docs/lessons/` and `docs/fr/lessons/` (one player, five parts). The landing page shows the player in a wide
  rounded card only once `docs/lessons/index.html` exists, and Part 1 loads on the first visit with no click
  (lesson-animator >= v5.3 player).
- **Light/Dark theme toggle** in the top header, persisted in `localStorage["site-theme"]` and synced live into
  the same-origin lesson player, lesson pages and lab via the `storage` event (lesson-animator >= v5.3 reads the
  same key).
- Chinese (subtitles only, to be checked by a native reader): `i18n/zh/module01-03-single-layer-edge-pair/transcript.md`.

## Layout

```text
build_site.py                     the builder (see its docstring for the sources)
i18n/strings.py                   page text, EN + FR (incl. the theme toggle labels and part_titles)
i18n/fr/module01-03-.../transcript.md   French narration (same sentences as the English one)
i18n/fr/EXAMPLES.md, quiz.json    French Track A guide and quiz (generator's "questions" format)
i18n/fr/lab_strings.py            French text for the lab page, the shared chrome, the model's levels,
                                  and the button-name patches inside the lab's own French strings
i18n/zh/module01-03-.../transcript.md   Chinese narration (subtitles only)
site_src/                         page template, styles, self-hosted fonts, quiz.js, lab screenshots
tools/check_sentences.py          EN = FR = ZH sentence count per slide (runs first in the build)
tools/strings_shape.mjs           same-shape check of the lab strings module's EN and FR copies
tools/test_site.py                Playwright test of the built site (pages, theme toggle, lessons)
tools/test_lab_site.py            Playwright test of the built lab's challenges and widgets, EN + FR
tools/capture_lab.py              lab screenshot for the landing page
lessons/part-N/                   lesson storyboards (Stage 5b; built into docs/lessons/part-N)
```

## Build, test, preview

```bash
P=/home/capeur/eda-venv/bin/python
$P build_site.py --repo ../eda-learning-lab03          # sentence check runs first; stops on a mismatch
python3 /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090 &   # Range-capable server
$P tools/test_site.py && $P tools/test_lab_site.py      # read BOTH language lines of each
kill %1                                                 # stop serve.py
```

The teacher clone (`../eda-learning-lab03`) is read-only for this repo: the module's quiz.json keeps the course
generator's `questions` format and the build normalizes it to the site's `items` format; the lab's strings module
carries its EN and FR copies in one file and the French lab gets the same file with `DEFAULT_LANG` patched to `fr`.

## Status

All stages done (Stage 6 hand-off, 2026-12-21): EN/FR pages, trilingual sentence-checked transcripts
(EN = FR = ZH, 142 sentences), FR lab end to end, theme toggle, and the five animated lessons (EN/FR voices,
EN/FR/ZH subtitles, one player per language). Tests green: `tools/test_site.py` 197 checks 0 failed,
`tools/test_lab_site.py` 174 ok 0 FAIL. See `WHAT_CHANGED.md` and `ai-workflow/README.md`; the stage-by-stage
record is at `../../tools/lab03-notes/UPGRADE_NOTES.md`.
