# Lab 03 (learn_pattern_matching · module01-03-single-layer-edge-pair) — Part 3 "The verdict and the marker", scene `pattern`

Transcript slides 12–17, 28 sentences in each language (EN / FR / ZH carry the same sentences per slide,
checked by `tools/check_sentences.py`). One storyboard drives EN and FR; ZH is subtitles-only
(`subs_build.py` against the EN timing). Data: `data/tiny-patterns.json`, the Lab 03 checker's `--json`
(`single_layer_edge_pair_check.py --json`) with `rules` scoped to **min_space only** — the N+1 ban
(CURRICULUM_MAP.md, Lab 03 row): no `min_width` / `min_enclosure` in the data, no `width` timeline key,
no width claim, so the engine derives only the single space marker {A,B} value 1 limit 2 and its both-ways
marker check passes (5 markers/measurements recomputed, all equal).

Part 3 opens by answering Part 2's closing card ("No. The gap between B and D is three.") with the B–D gap
measurement already on screen, then measures A–D (gap eight), teaches the comparison that decides every pair
(gap < limit), what passing pairs leave behind (nothing), the marker schema (layer, shapes left-first, gap,
limit), and the single marker on the chip — then closes on the A–V guess answered by Part 4.

## Curriculum gates (CURRICULUM_MAP.md, enforced in this storyboard)

- **(a) Intro bridge from Lab 02:** owned by Part 1; Part 3 opens with Part 2's answer, no re-teaching.
- **(b) Zero overlap:** the neighbor conditions (same layer, shared height) are recalled only inside question
  replies, never re-taught; no Lab 02 widget (shape/edge inspector, geometry stats) is rebuilt; the marker
  schema is Lab 03-owned and introduced here (S15–S16), not before.
- **(c) Handoff hook to Lab 04:** owned by Part 5 (the final part), not Part 3 — Part 3 closes on its
  pause-and-guess card, answered by Part 4's first slide.
- **(d) N+1 ban:** space-only keys (`camera`, `focus`, `hl`, `gap`, `dim`, `markers`); D's thinness is never
  flagged, measured or explained; no scanline, emit/count, enclosure or cross-layer content; the Width bench
  mode stays unused (Lab 04's reveal); the closing card's replies defer the via-skip explanation to Part 4.

## Checkpoints (v5.3 `questions` + legacy `question`)

- **Mid-part Pause & Predict q0** (`questions[0]`, card overlay `{"type": "question", "q": 0}`): auto-pauses
  at `@everything+0.5` — after slide 13 sentence 1 ("Here is the comparison that decides everything." /
  « Voici la comparaison qui décide de tout. »), **before** sentence 2 states the breaking condition
  ("A pair breaks the rule only when its gap is smaller than the limit."). A designed 3.0 s pause
  (`pauses` on `@everything`, edge end) carries the card in both languages; the scene dims to 0.25 under the
  card. 3 options, instant EN/FR replies, Skip/Continue. Reactions: `pulse` B on the correct option,
  `shake` D / A on the wrong ones (all M1 shapes, in focus, so every reaction kind is visible).
- **Mid-part Pause & Predict q1** (`questions[1]`, card overlay `{"type": "question", "q": 1}`): auto-pauses
  at `@markerEnd+0.5` — after slide 15 sentence 1 ("When a pair breaks the rule, the matcher records a
  marker."), **before** sentences 2–5 list the marker fields. Designed 3.0 s pause on `@markerEnd`
  (edge end); dim 0.25 under the card. The plan's checkpoint, anchored at the sentence end instead of
  mid-sentence at `@matcher` (same pattern as Parts 1–2: the auto-pause must not cut a sentence).
  Reactions: `pulse` A on the correct option, `shake` B / A on the wrong ones.
- **Closing question** (legacy `question`, card overlay without `q`): at `slide:17:end+0.3`, the
  transcript's own "Pause and guess" — does the pair A and V get checked? Answered by Part 4.
- Two mid-part checkpoints (the Stage 5b spec allows 1–2; the Stage 3 plan listed only q1): q0 covers the
  part's first idea (the comparison/verdict), q1 the second (the marker schema) — one checkpoint per idea,
  mirroring Part 2's one-per-condition rationale. Both sit in designed pauses so the auto-pause never cuts
  a sentence.

## Deviations from the Stage 3 plan (LESSON_PLANS.md), all for the binding pre-reveal / collision rules

1. **q0 added** (see above); q1 kept with the plan's text, options and replies.
2. **q1 anchored at `@markerEnd+0.5`** (end of slide 15 sentence 1, inside a designed 3.0 s pause) instead
   of mid-sentence at `@matcher` — the auto-pause must not cut a sentence (Parts 1–2 precedent).
3. **`eight` anchor written `eight#1` / `huit#1`**: the bare word matches "eighteen" / "dix-huit" in
   slide 12 sentence 3 first (substring semantics); `#1` lands on sentence 6 ("The gap between A and D is
   eight."), verified against the real timing words in both languages.
4. **Redundant `@gap` timeline key removed**: `initial` already carries camera `B,D` + gap `[B,D]`; the
   no-op key fired 1.11 s into the FR audio, inside the 1.3 s camera move (checker warning).
5. **Vocab split into two 2-item columns** (x 30 / x 62, y 5) instead of one 4-item list at x 62, y 10:
   in the `A,B` camera a 4-item vocab box (≈210 px tall) reaches down over shape B (checker warning);
   two 2-item columns fit the top band clear of A, B and D in both languages.
6. **`markers: 0` added at `@via` and the counter window ended at `@via`**: the S16 marker badge sits at
   mid-stage exactly where the S17 bigq text renders (visible on the contact sheet); clearing it focuses S17
   on the highlighted V,A pair. Part 4's `initial` re-shows the marker (`markers: 1`).
7. **`gap: "none"` added at `@via`** so the stale A–B measurement does not stay on screen during the via
   slide (same as Part 2's deviation 4).
8. **Closing dim at `slide:17`** per the plan (the bigq needs the dimmed scene so it never covers a shape);
   the V,A highlight window runs `@via` → end under it.

## Scenes (anchor words EN / FR)

| Slide | Scene | Main changes |
|---|---|---|
| 12 | The answer | initial camera `B,D` + gap `[B,D]` (carried from Part 2); headline "No: the gap is **three**" + sub on *passes#0 / passe#0*; camera `A,D` + gap `[A,D]` + tag on *eight#1 / huit#1* (S6) |
| 13 | The comparison | camera `chip` + gap none on *comparison / comparaison*; **q0 card** in the designed pause after *everything / tout* (edge end); dim back + eq "gap < limit" on *smaller / petit* |
| 14 | Passing pairs | headline + stamp "no marker" on *nothing / rien* |
| 15 | The marker | camera `A,B` + gap `[A,B]` on *matcher*; **q1 card** in the designed pause after *marker#0 / marqueur#0* (edge end); dim back + vocab columns on *layer / couche*, *left / gauche*, *gap / écart* (S19), *limit / limite* (S20) |
| 16 | One marker | `markers: 1` on *marker#0 / marqueur#0* (S23) + counter window; headline sub on *names / nomme* (S24) |
| 17 | A and V | dim 0.25 at slide start; camera `chip` + focus `all` + hl `[V,A]` + gap none + markers 0 on *via*; bigq "A and V: checked?"; highlight window `[V,A]` to end; closing card at `slide:17:end+0.3` |

## Commands (from the site repo root, teacher clone at ../eda-learning-lab03)

```bash
SK=~/.vibe/skills/lesson-animator; PY=/home/capeur/eda-venv/bin/python; unset LD_LIBRARY_PATH
# data (space-only, N+1 ban)
$PY ../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/examples/single_layer_edge_pair_check.py --json > lessons/part-3/data/tiny-patterns.json
# draft timing (silent) + draft pages
for L in en fr; do
  $PY $SK/scripts/draft_timing.py --transcript <transcript-$L> --slides 12-17 --lang $L --storyboard lessons/part-3/storyboard.json --repo ../eda-learning-lab03 --out-audio build/lessons/part-3/draft-$L.m4a --out-timing build/lessons/part-3/draft-timing-$L.json
  $PY $SK/scripts/build_lesson.py --storyboard lessons/part-3/storyboard.json --timing build/lessons/part-3/draft-timing-$L.json --audio build/lessons/part-3/draft-$L.m4a --lang $L --out build/lessons/part-3/draft-$L --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-3/data/tiny-patterns.json
done
$PY $SK/scripts/check_lesson.py build/lessons/part-3/draft-en/index.html build/lessons/part-3/draft-fr/index.html --sheets build/lessons/part-3/check-draft
# voice (edge-tts; retried in a loop — the service rate-limits bursts; finished sentences are cached in .cache/voice)
$PY $SK/scripts/voice_build.py --transcript <transcript-en> --slides 12-17 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --storyboard lessons/part-3/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-3/lesson-en.m4a --out-timing build/lessons/part-3/timing-en.json
$PY $SK/scripts/voice_build.py --transcript i18n/fr/module01-03-single-layer-edge-pair/transcript.md --slides 12-17 --lang fr --voice fr-FR-RemyMultilingualNeural --rate=-4% --storyboard lessons/part-3/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-3/lesson-fr.m4a --out-timing build/lessons/part-3/timing-fr.json
# ZH subtitles + final pages (EN voice + FR/ZH subs; FR voice + EN/ZH subs)
$PY $SK/scripts/subs_build.py --transcript i18n/zh/module01-03-single-layer-edge-pair/transcript.md --slides 12-17 --lang zh --against build/lessons/part-3/timing-en.json --out build/lessons/part-3/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-3/storyboard.json --timing build/lessons/part-3/timing-en.json --audio build/lessons/part-3/lesson-en.m4a --lang en --out docs/lessons/part-3 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-3/data/tiny-patterns.json --subs fr=build/lessons/part-3/timing-fr.json --subs zh=build/lessons/part-3/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-3/storyboard.json --timing build/lessons/part-3/timing-fr.json --audio build/lessons/part-3/lesson-fr.m4a --lang fr --out docs/fr/lessons/part-3 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-3/data/tiny-patterns.json --subs en=build/lessons/part-3/timing-en.json --subs zh=build/lessons/part-3/subs-zh.json
$PY $SK/scripts/check_lesson.py docs/lessons/part-3/index.html docs/fr/lessons/part-3/index.html --sheets build/lessons/part-3/check-final
# players + site (same config as Parts 1-2; titles files list all 5 part titles from i18n/strings.py)
$PY $SK/scripts/build_player.py --lessons docs/lessons --lang en --heading "Single-layer edge-pair (space)" --eyebrow "Lab 03 · animated lessons" --other fr=../fr/lessons/index.html --back ../index.html --back-label "Back to the lab page" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Open the browser lab" --storage-key lab03-pattern-lessons --titles build/lessons/part-3/titles-en.json
$PY $SK/scripts/build_player.py --lessons docs/fr/lessons --lang fr --heading "Paire de bords sur une couche (espace)" --eyebrow "Lab 03 · leçons animées" --other en=../../lessons/index.html --back ../index.html --back-label "Retour à la page du lab" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Ouvrir le lab dans le navigateur" --storage-key lab03-pattern-lessons --titles build/lessons/part-3/titles-fr.json
$PY build_site.py --repo ../eda-learning-lab03
$PY $SK/scripts/serve.py docs 8090 &   # then: $PY tools/test_site.py; kill the server
```

## Results (2026-12-21)

- Draft timing (silent): EN 100.6 s, FR 113.0 s, 28 sentences each; check_lesson.py **0 errors,
  0 warnings** both languages after two iteration rounds: (1) the `eight` anchor matched "eighteen" /
  "dix-huit" in slide 12 sentence 3 first (substring semantics) — fixed with `eight#1` / `huit#1`;
  (2) three warnings fixed — the 4-item vocab box reached down over shape B in the `A,B` camera (split
  into two 2-item columns at x 30 / x 62, y 5), the redundant `@gap` camera key fired 1.11 s into the FR
  audio inside the 1.3 s camera move (removed; `initial` already carries the B–D shot), and the S16 marker
  badge rendered exactly over the S17 bigq text on the contact sheet (`markers: 0` at `@via`, counter
  window ended at `@via`).
- Voice (edge-tts, `--rate=-4%`, workdir `.cache/voice`, retried in two background loops through
  `NoAudioReceived` rate-limit streaks — finished sentences are cached): EN `en-US-AndrewMultilingualNeural`
  113.7 s, FR `fr-FR-RemyMultilingualNeural` 123.5 s, 28 sentences each, **words = exact** in both timing
  files (edge-tts WordBoundary timings). All 16 anchors re-verified against the real timing words in both
  languages (engine `findWords` semantics), including `eight#1` / `huit#1` and the edge-end anchors
  `everything` / `tout` and `markerEnd` (`marker#0` / `marqueur#0`).
- Pre-reveal verified on the real timings: q0 pauses at 28.7 s (EN) / 29.8 s (FR), inside the designed
  gap between slide 13 sentence 1 (ends 28.16 / 29.25) and the rule sentence 2 (starts 31.63 / 33.27);
  q1 pauses at 61.3 s / 66.7 s, inside the gap between slide 15 sentence 1 (ends 60.80 / 66.18) and the
  marker-fields sentence 2 (starts 64.27 / 70.19).
- Final pages (`docs/lessons/part-3`, `docs/fr/lessons/part-3`, with FR/EN + ZH subtitles):
  check_lesson.py **0 errors, 0 warnings** both languages; claims 4/4 (B–D gap 3 vs limit 2, A–D gap 8 vs
  limit 2, A–B gap 1 < limit 2, 1 marker); pattern data all equal (5 checks, 1 marker, dataDiffer 0);
  checkpoints at 28.7 / 61.3 / 110.6 s (EN) and 29.8 / 66.7 / 119.9 s (FR); script per frame 95 % under
  1.2 ms on a CPU slowed 6×. Contact sheets of both languages inspected: vocab columns clear of A, B, D;
  bigq and closing card free of the marker badge.
- Players (`docs/lessons/index.html`, `docs/fr/lessons/index.html`): 3 parts each (EN 5.7 min, FR 6.2 min),
  titles from the titles files (all 5 part titles from `i18n/strings.py part_titles`), subpath-safe
  language links (`../fr/lessons/index.html` / `../../lessons/index.html`), back links to the lab pages,
  same storage key `lab03-pattern-lessons` as Parts 1–2.
- Site: `build_site.py --repo ../eda-learning-lab03` rebuilt `docs/` (8.4 MB, lessons preserved, sentence
  check clean); served on :8090 with `serve.py`; `tools/test_site.py` → **173 checks, 0 failed**
  (EN 80, FR 80, static 13), including the part-3 checks: no console error, no failed request, 0 external
  requests, `window.__lesson.errors` empty, `pattern.dataDiffer = 0` (5 checks, 1 marker), subtitles menu
  with the other language + 中文, Sounds button, audio 200, player lists 3 of 5 parts. Server stopped
  afterwards (port 8090 free). Not committed, not pushed.
