# How this lab was built with AI

Lab 03 (single-layer edge-pair, `min_space` — pattern matching course) was upgraded stage by stage with
Mistral Vibe, using the `lab-upgrade` skill, and the lessons are made with the `lesson-animator` skill
(v5.9 `pattern` scene). Every change was reviewed and run by the student; nothing was committed or pushed in
the teacher's repository, and this site repo is committed and pushed only when the student asks.

- The stage-by-stage record (`UPGRADE_NOTES.md`: decisions, golden cross-checks, commands, Gate 0 findings)
  lives outside both repos at `../../tools/lab03-notes/UPGRADE_NOTES.md`, next to `GATE0_AUDIT.md`,
  `LESSON_PLANS.md`, `stage3_facts.py` and the Stage 5/5b session logs.
- What the site is: **lessons only** (no slide video, no deck): five animated lessons, EN / FR voices,
  EN / FR / ZH subtitles (one player per language), the 10-challenge browser lab, Track A (the checker and the
  example files), an 8-item quiz, the full transcript. See `../README.md` and `../WHAT_CHANGED.md`.

Stage 6 (hand-off, 2026-12-21) completed this page. What was built: a **lessons-only** bilingual site — five
animated lessons with EN/FR voices and EN/FR/ZH subtitles, the browser lab, Track A, the quiz, the full
transcript — plus this record.

Timeline:

- Stages 1–4 done 2026-12-21: audit + Gate 0 (read-only), the golden checker with exact written rules and six
  trap instances, the 29-slide / 5-part transcript (lint clean, one idea per sentence), the browser lab
  rebuilt behind a `userActed` gate (0 pass on load / Start / Reset / reveal). Recorded in
  `../../tools/lab03-notes/UPGRADE_NOTES.md`.
- Stage 5, 2026-12-21: this site repo created from the `eda-placement-module-lab7` lessons-only template
  (fresh `git init -b main`); EN/FR shells, FR transcript/EXAMPLES/quiz/lab strings, ZH transcript for
  subtitles only, sentence-count check EN = FR = ZH per slide, theme toggle, both suites green
  (the session hit its turn limit during optional polish; the gate commands were re-run manually and passed).
- Stage 5b, 2026-12-21: storyboards one session per part (`lessons/part-1..5/`), voices built by the student
  (EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, `--rate=-4%`, word-exact timings),
  each part built into `docs/lessons/part-N` and `docs/fr/lessons/part-N` with ZH subtitles, players rebuilt
  after each part.
- Stage 6 (2026-12-21): clone `git status` verified (only the module dir and the tool dir changed, nothing
  committed), site rebuilt, both suites re-run green (`tools/test_site.py` 197 checks 0 failed;
  `tools/test_lab_site.py` 174 ok 0 FAIL), `../WHAT_CHANGED.md` written, this hand-off page created,
  `UPGRADE_NOTES.md` moved to `../../tools/lab03-notes/UPGRADE_NOTES.md`.

The problems met (wrong shared GOLDENS constants, the shared framework's N+1 widget injection, the upstream
8/8 auto-pass anti-gaming loopholes, latent JS-vs-Python enclosure divergences, the Stage 5 turn-limit
interruption) and their fixes are in `../WHAT_CHANGED.md` and the UPGRADE_NOTES. Result: all tests green —
`tools/check_sentences.py` clean (EN/FR/ZH 142 sentences), `tools/test_site.py` 197 checks 0 failed,
`tools/test_lab_site.py` 174 ok 0 FAIL, the module checker 69 PASS / 0 FAIL / 0 DELTA, `"words": "exact"` on
every part in both voices.
