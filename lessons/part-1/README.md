# Lab 03 (learn_pattern_matching · module01-03-single-layer-edge-pair) — Part 1 "How close is too close?", scene `pattern`

Transcript slides 1–5, 27 sentences in each language (EN / FR / ZH carry the same sentences per slide,
checked by `tools/check_sentences.py`). One storyboard drives EN and FR; ZH is subtitles-only
(`subs_build.py` against the EN timing). Data: `data/tiny-patterns.json`, the Lab 03 checker's `--json`
(`single_layer_edge_pair_check.py --json`) with `rules` scoped to **min_space only** — the N+1 ban
(CURRICULUM_MAP.md, Lab 03 row): no `min_width` / `min_enclosure` in the data, no `width` timeline key,
no width claim, so the engine derives no Lab 04 width marker and its both-ways marker check passes
(1 space marker {A,B} value 1 limit 2; measurements A–B 1, A–D 8, B–D 3).

## Curriculum gates (CURRICULUM_MAP.md, enforced in this storyboard)

- **(a) Intro bridge from Lab 02:** slide 1 narration opens with it ("Lab 02 gave you every edge of every
  shape. Now we compare the facing edges of two shapes.") — a one-sentence reference, no re-teaching of
  edge extraction; the slide 2 headline is "The chip from **Lab 02**".
- **(b) Zero overlap:** the canonical instance is referenced, not re-introduced; no Lab 02 widget
  (shape/edge inspector, geometry stats) is rebuilt; the scene shows only Lab 03-owned ideas (facing
  edges, the gap, min space).
- **(c) Handoff hook to Lab 04:** owned by Part 5 (the final part), not Part 1 — Part 1 closes on its
  pause-and-guess card, answered by Part 2's first slide.
- **(d) N+1 ban:** space-only keys (`camera`, `focus`, `hl`, `edges`, `dim`, `markers: 0`); D's thinness
  is never flagged, measured or explained; no scanline, emit/count, enclosure or cross-layer content.

## Checkpoints (v5.3 `questions` + legacy `question`)

- **Mid-part Pause & Predict** (`questions[0]`, card overlay `{"type": "question", "q": 0}`): auto-pauses
  at `@sideEnd+0.5` — after slide 4 sentence 2 ("They sit side by side." / « Elles sont côte à côte »),
  **before** sentence 3 names the facing edges. A designed 3.0 s pause (`pauses` on `@sideEnd`) carries
  the card in both languages; the scene dims to 0.25 under the card. 3 options, instant EN/FR replies,
  Skip/Continue, anim reactions (`pulse` A on the correct option, `shake` on the wrong ones).
  - *Deviation from the Stage 3 plan (LESSON_PLANS.md):* the plan anchored this checkpoint at `@facing`
    (slide 4 sentence 4), but sentence 3 already says "The right edge of A faces the left edge of B" —
    the answer would be spoken before the pause, violating the binding pre-reveal rule (auto-lab
    SKILL.md, Stage 5b rule 4: "NEVER ask a question … already spoken in the sentences before the
    pause"). The checkpoint was moved one sentence earlier; question text, options and replies are the
    plan's own.
- **Closing question** (legacy `question`, card overlay without `q`): at `slide:5:end+0.3`, the
  transcript's own "Pause and guess" — is the A–B gap smaller than two, or larger? Answered by Part 2.
- One mid-part checkpoint (not two): Part 1 is five slides; the only other pre-reveal slot (the M1/M2
  limit values on slide 3) would be a pure guess of an arbitrary constant, which the non-trivial
  pre-reveal rule forbids.

Other deviations from the plan, both for the same pre-reveal/collision rules: the scene dims at
`@small-0.5` (when the bigq appears) instead of `slide:5`, so the coordinates "A ends at ten. B starts
at eleven." stay fully visible; the dim under the mid-part card starts at `@sideEnd-0.2` so the dim move
(0.6 s) completes before the card fades in (dimmed layers are excluded from the checker's collision
test).

## Scenes (anchor words EN / FR)

| Slide | Scene | Main changes |
|---|---|---|
| 1 | Hook | headline "How close is **too close**?"; the whole chip (camera `full`) |
| 2 | The chip from Lab 02 | camera `chip` on *chip / puce*; headline + sub appearing on *Five / Cinq* |
| 3 | The min space rule | `focus: M1` on *min / min* (M2/VIA dim); `term` card "Min space"; tags "M1: two" / "M2: two" on *two#0 / deux#0*, *two#1 / deux#1* |
| 4 | Facing edges | camera `A,B` + `hl` A,B on *Look / Regardez*; **mid-part checkpoint** in the designed pause after *side#1 / côte#1* (edge `end`); dim back to 1 + amber `edges` A:right, B:left on *right / droit* (the reveal); headline sub on *gap / écart* |
| 5 | Pause and guess | dim 0.25 from *small / petit* − 0.5 s; `bigq` "Small, but how small?"; closing question card at `slide:5:end+0.3` |

## Commands (from the site repo root, teacher clone at ../eda-learning-lab03)

```bash
SK=~/.vibe/skills/lesson-animator; PY=/home/capeur/eda-venv/bin/python; unset LD_LIBRARY_PATH
# data (space-only, N+1 ban)
$PY ../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/examples/single_layer_edge_pair_check.py --json > lessons/part-1/data/tiny-patterns.json
# draft timing (silent) + draft pages
for L in en fr; do
  $PY $SK/scripts/draft_timing.py --transcript <transcript-$L> --slides 1-5 --lang $L --storyboard lessons/part-1/storyboard.json --repo ../eda-learning-lab03 --out-audio build/lessons/part-1/draft-$L.m4a --out-timing build/lessons/part-1/draft-timing-$L.json
  $PY $SK/scripts/build_lesson.py --storyboard lessons/part-1/storyboard.json --timing build/lessons/part-1/draft-timing-$L.json --audio build/lessons/part-1/draft-$L.m4a --lang $L --out build/lessons/part-1/draft-$L --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-1/data/tiny-patterns.json
done
$PY $SK/scripts/check_lesson.py build/lessons/part-1/draft-en/index.html build/lessons/part-1/draft-fr/index.html --sheets build/lessons/part-1/check-draft
# voice (edge-tts; retried in a loop — the service rate-limits bursts; finished sentences are cached in .cache/voice)
$PY $SK/scripts/voice_build.py --transcript <transcript-en> --slides 1-5 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --storyboard lessons/part-1/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-1/lesson-en.m4a --out-timing build/lessons/part-1/timing-en.json
$PY $SK/scripts/voice_build.py --transcript i18n/fr/module01-03-single-layer-edge-pair/transcript.md --slides 1-5 --lang fr --voice fr-FR-RemyMultilingualNeural --rate=-4% --storyboard lessons/part-1/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-1/lesson-fr.m4a --out-timing build/lessons/part-1/timing-fr.json
# ZH subtitles + final pages (EN voice + FR/ZH subs; FR voice + EN/ZH subs)
$PY $SK/scripts/subs_build.py --transcript i18n/zh/module01-03-single-layer-edge-pair/transcript.md --slides 1-5 --lang zh --against build/lessons/part-1/timing-en.json --out build/lessons/part-1/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-1/storyboard.json --timing build/lessons/part-1/timing-en.json --audio build/lessons/part-1/lesson-en.m4a --lang en --out docs/lessons/part-1 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-1/data/tiny-patterns.json --subs fr=build/lessons/part-1/timing-fr.json --subs zh=build/lessons/part-1/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-1/storyboard.json --timing build/lessons/part-1/timing-fr.json --audio build/lessons/part-1/lesson-fr.m4a --lang fr --out docs/fr/lessons/part-1 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-1/data/tiny-patterns.json --subs en=build/lessons/part-1/timing-en.json --subs zh=build/lessons/part-1/subs-zh.json
$PY $SK/scripts/check_lesson.py docs/lessons/part-1/index.html docs/fr/lessons/part-1/index.html --sheets build/lessons/part-1/check-final
```

## Results (2026-12-21)

- Draft timing (silent): EN 90.5 s, FR 103.5 s, 27 sentences each; check_lesson.py **0 errors,
  0 warnings** both languages; claims 1/1; pattern data 5 marker(s)/measurement(s) recomputed, all equal.
- Voice (edge-tts, `--rate=-4%`, workdir `.cache/voice`): EN `en-US-AndrewMultilingualNeural` 107.3 s,
  FR `fr-FR-RemyMultilingualNeural` 114.9 s, 27 sentences each, **words = exact** in both timing files
  (edge-tts WordBoundary timings). The service rate-limits bursts (`NoAudioReceived` streaks); the build
  was retried in a loop — finished sentences are cached, so reruns resume.
- Pre-reveal verified on the real timings: the mid-part checkpoint pauses at 75.5 s (EN) / 79.0 s (FR),
  inside the designed 3.0 s gap between slide 4 sentence 2 (ends 74.96 / 78.50) and the reveal
  sentence 3 (starts 78.71 / 82.52).
- Final pages (`docs/lessons/part-1`, `docs/fr/lessons/part-1`, with FR/EN + ZH subtitles):
  check_lesson.py **0 errors, 0 warnings** both languages; claims 1/1; pattern data all equal
  (5 checks, 1 marker, dataDiffer 0); script per frame 95 % under 1.1 ms on a CPU slowed 6×.
- Checkpoint UX (Playwright on the built page): auto-pause exactly at the checkpoint, card with 3 visible
  options + Skip/Continue, instant reply on click, `pulse` reaction on A for the correct option, audio
  stays paused, auto-resume ~2.5 s later, zero console errors.
- Players (`docs/lessons/index.html`, `docs/fr/lessons/index.html`): 1 part each, titles from
  `i18n/strings.py part_titles`, subpath-safe language links (`../fr/lessons/index.html` /
  `../../lessons/index.html`), back link `../index.html`.
- Site: `build_site.py --repo ../eda-learning-lab03` rebuilt `docs/` (lessons preserved); served on
  :8090 with `serve.py`; `tools/test_site.py` → **141 checks, 0 failed** (EN 64, FR 64, static 13),
  including part-1 auto-load, theme sync into player + part page, pattern.dataDiffer = 0, subtitles
  menu with the other language + 中文, audio 200, 0 console errors / 0 external requests. Server stopped
  afterwards. Not committed, not pushed.
