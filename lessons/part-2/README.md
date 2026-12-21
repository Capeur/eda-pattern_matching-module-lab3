# Lab 03 (learn_pattern_matching · module01-03-single-layer-edge-pair) — Part 2 "Who is a neighbor?", scene `pattern`

Transcript slides 6–11, 30 sentences in each language (EN / FR / ZH carry the same sentences per slide,
checked by `tools/check_sentences.py`). One storyboard drives EN and FR; ZH is subtitles-only
(`subs_build.py` against the EN timing). Data: `data/tiny-patterns.json`, the Lab 03 checker's `--json`
(`single_layer_edge_pair_check.py --json`) with `rules` scoped to **min_space only** — the N+1 ban
(CURRICULUM_MAP.md, Lab 03 row): no `min_width` / `min_enclosure` in the data, no `width` timeline key,
no width claim, markers stay 0 all part, so the engine derives no Lab 04 width marker and its both-ways
marker check passes (1 space marker {A,B} value 1 limit 2; measurements A–B 1, A–D 8, B–D 3).

Part 2 opens by answering Part 1's closing card ("Smaller. The gap between A and B is one.") with the
A–B gap measurement already on screen, then teaches the two neighbor conditions (same layer, shared
height) and the gap as a horizontal subtraction, and closes on the B–D guess answered by Part 3.

## Curriculum gates (CURRICULUM_MAP.md, enforced in this storyboard)

- **(a) Intro bridge from Lab 02:** owned by Part 1; Part 2 opens with Part 1's answer, no re-teaching.
- **(b) Zero overlap:** the canonical instance and the marker schema are referenced, not re-introduced;
  no Lab 02 widget (shape/edge inspector, geometry stats) is rebuilt; the scene shows only Lab 03-owned
  ideas (neighbor conditions, the gap measurement).
- **(c) Handoff hook to Lab 04:** owned by Part 5 (the final part), not Part 2 — Part 2 closes on its
  pause-and-guess card, answered by Part 3's first slide.
- **(d) N+1 ban:** space-only keys (`camera`, `focus`, `hl`, `edges`, `gap`, `dim`, `markers: 0`); D's
  thinness is never flagged, measured or explained; no scanline, emit/count, enclosure or cross-layer
  content; the Width bench mode stays unused (Lab 04's reveal).

## Checkpoints (v5.3 `questions` + legacy `question`)

- **Mid-part Pause & Predict q0** (`questions[0]`, card overlay `{"type": "question", "q": 0}`): auto-pauses
  at `@layerEnd+0.5` — after slide 7 sentence 2 ("Both shapes must sit on the same layer." / « Les deux
  formes doivent être sur la même couche. »), **before** sentence 3 reveals C's layer ("C sits on M2, so C
  never pairs with A or B."). A designed 3.0 s pause (`pauses` on `@layerEnd`) carries the card in both
  languages; the scene dims to 0.25 under the card. 3 options, instant EN/FR replies, Skip/Continue.
  Reactions: `pulse` C (green ring, drawn in the always-visible reaction layer) on the correct option,
  `flash` on the wrong ones — `shake` would be invisible on C, which sits on the focus-dimmed M2 layer.
- **Mid-part Pause & Predict q1** (`questions[1]`, card overlay `{"type": "question", "q": 1}`): auto-pauses
  at `@shapeEnd+0.5` — after slide 8 sentence 2 ("Drop a shadow straight down from each shape."), **before**
  sentences 3–6 reveal the shared band and name the projection overlap. Designed 3.0 s pause on `@shapeEnd`;
  dim 0.25 under the card. The plan's checkpoint, anchored at the sentence end instead of mid-sentence
  (same pattern as Part 1). Reactions: `pulse` A on the correct option, `shake` B / A on the wrong ones.
- **Closing question** (legacy `question`, card overlay without `q`): at `slide:11:end+0.3`, the
  transcript's own "Pause and guess" — is the B–D gap smaller than two? Answered by Part 3.
- Two mid-part checkpoints (the Stage 5b spec allows 1–2; the Stage 3 plan listed only q1): q0 covers
  neighbor condition 1 (layer), q1 covers condition 2 (shared height) — one checkpoint per condition,
  which is the part's theme. Both sit in designed pauses so the auto-pause never cuts a sentence.

## Deviations from the Stage 3 plan (LESSON_PLANS.md), all for the binding pre-reveal / collision rules

1. **q0 added** (see above); q1 kept with the plan's text, options and replies except note 3.
2. **q1 anchored at `@shapeEnd+0.5`** (end of the shadow sentence, inside a designed 3.0 s pause) instead
   of mid-sentence at `@shadow` — the auto-pause must not cut a sentence (Part 1 precedent).
3. **q1's "They only touch" reply softened** to "No. They share a real band, not just a touch." — the
   plan's "Touching would not count" would pre-teach slide 9's touching trap before the narration reaches it.
4. **`gap: "none"` added at `@look`** so the stale A–B measurement does not stay on screen during the B–D
   slide (and must not spoil the closing card).
5. **Closing dim at `slide:11:end-0.4`** instead of `slide:11`, so the B–D highlight stays bright through
   the slide 11 narration and only dims for the card.
6. **B–D space claim added** (`{ "space": ["B","D"], "value": 3, "limit": 2 }`) to back the closing card's
   "the gap is three" replies; the plan listed only the A–B claim.
7. **S9 headline shortened** to "Touching does not count" / « Se toucher ne compte pas » and the "not
   neighbors" stamp moved to x 3, y 22: the stamp renders at 6 cqw rotated −9°, and at the plan's position
   its bounding box ran off the stage and covered shape D (checker warnings). The eq moved to x 50, y 10
   for the same reason (it ran off the right edge over D's sliver in the A,B camera).

## Scenes (anchor words EN / FR)

| Slide | Scene | Main changes |
|---|---|---|
| 6 | The answer | initial camera `A,B` + `gap [A,B]` (carried from Part 1); headline "Smaller: the gap is **one**"; 1.2 s pause after *gap / écart* |
| 7 | Same layer | camera `chip` + `gap none` on *first / première*; **q0 card** in the designed pause after *layer#1 / couche#1* (edge end); dim back + tag "C sits on M2: never pairs" on *M2* |
| 8 | Shared height | amber `edges` on A/B vertical edges on *shadow / ombre*; **q1 card** in the designed pause after *shape / forme* (edge end); dim back + tags on *covers#0 / couvre#0*, *covers#1 / couvre#1*, *band / bande*; `term` "Projection overlap" on *projection* |
| 9 | Touching trap | `edges` cleared on *Touching / toucher#0*; headline + stamp "not neighbors" |
| 10 | Measuring | camera `A,B` + `gap [A,B]` on *horizontal / horizontale*; `eq` builds *Eleven / Onze* − *ten / dix* = *one / un#1* |
| 11 | B and D | camera `B,D` + `hl` + highlight window on *look / Regardez*, `gap none`; headline sub on *overlap / chevauchent*; dim for the closing card at `slide:11:end-0.4` |

## Commands (from the site repo root, teacher clone at ../eda-learning-lab03)

```bash
SK=~/.vibe/skills/lesson-animator; PY=/home/capeur/eda-venv/bin/python; unset LD_LIBRARY_PATH
# data (space-only, N+1 ban)
$PY ../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/examples/single_layer_edge_pair_check.py --json > lessons/part-2/data/tiny-patterns.json
# draft timing (silent) + draft pages
for L in en fr; do
  $PY $SK/scripts/draft_timing.py --transcript <transcript-$L> --slides 6-11 --lang $L --storyboard lessons/part-2/storyboard.json --repo ../eda-learning-lab03 --out-audio build/lessons/part-2/draft-$L.m4a --out-timing build/lessons/part-2/draft-timing-$L.json
  $PY $SK/scripts/build_lesson.py --storyboard lessons/part-2/storyboard.json --timing build/lessons/part-2/draft-timing-$L.json --audio build/lessons/part-2/draft-$L.m4a --lang $L --out build/lessons/part-2/draft-$L --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-2/data/tiny-patterns.json
done
$PY $SK/scripts/check_lesson.py build/lessons/part-2/draft-en/index.html build/lessons/part-2/draft-fr/index.html --sheets build/lessons/part-2/check-draft
# voice (edge-tts; retried in a loop — the service rate-limits bursts; finished sentences are cached in .cache/voice)
$PY $SK/scripts/voice_build.py --transcript <transcript-en> --slides 6-11 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --storyboard lessons/part-2/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-2/lesson-en.m4a --out-timing build/lessons/part-2/timing-en.json
$PY $SK/scripts/voice_build.py --transcript i18n/fr/module01-03-single-layer-edge-pair/transcript.md --slides 6-11 --lang fr --voice fr-FR-RemyMultilingualNeural --rate=-4% --storyboard lessons/part-2/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-2/lesson-fr.m4a --out-timing build/lessons/part-2/timing-fr.json
# ZH subtitles + final pages (EN voice + FR/ZH subs; FR voice + EN/ZH subs)
$PY $SK/scripts/subs_build.py --transcript i18n/zh/module01-03-single-layer-edge-pair/transcript.md --slides 6-11 --lang zh --against build/lessons/part-2/timing-en.json --out build/lessons/part-2/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-2/storyboard.json --timing build/lessons/part-2/timing-en.json --audio build/lessons/part-2/lesson-en.m4a --lang en --out docs/lessons/part-2 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-2/data/tiny-patterns.json --subs fr=build/lessons/part-2/timing-fr.json --subs zh=build/lessons/part-2/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-2/storyboard.json --timing build/lessons/part-2/timing-fr.json --audio build/lessons/part-2/lesson-fr.m4a --lang fr --out docs/fr/lessons/part-2 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-2/data/tiny-patterns.json --subs en=build/lessons/part-2/timing-en.json --subs zh=build/lessons/part-2/subs-zh.json
$PY $SK/scripts/check_lesson.py docs/lessons/part-2/index.html docs/fr/lessons/part-2/index.html --sheets build/lessons/part-2/check-final
# players + site (same config as Part 1; titles files list all 5 part titles from i18n/strings.py)
$PY $SK/scripts/build_player.py --lessons docs/lessons --lang en --heading "Single-layer edge-pair (space)" --eyebrow "Lab 03 · animated lessons" --other fr=../fr/lessons/index.html --back ../index.html --back-label "Back to the lab page" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Open the browser lab" --storage-key lab03-pattern-lessons --titles build/lessons/part-2/titles-en.json
$PY $SK/scripts/build_player.py --lessons docs/fr/lessons --lang fr --heading "Paire de bords sur une couche (espace)" --eyebrow "Lab 03 · leçons animées" --other en=../../lessons/index.html --back ../index.html --back-label "Retour à la page du lab" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Ouvrir le lab dans le navigateur" --storage-key lab03-pattern-lessons --titles build/lessons/part-2/titles-fr.json
$PY build_site.py --repo ../eda-learning-lab03
$PY $SK/scripts/serve.py docs 8090 &   # then: $PY tools/test_site.py; kill the server
```

## Results (2026-12-21)

- Draft timing (silent): EN 107.6 s, FR 123.9 s, 30 sentences each; check_lesson.py **0 errors,
  0 warnings** both languages; claims 2/2; pattern data 5 marker(s)/measurement(s) recomputed, all equal.
  Two iteration rounds fixed checker warnings: the 6 cqw rotated "not neighbors" stamp ran off the stage
  and covered shape D at the plan's position (moved to x 3, y 22, headline shortened), and the eq ran off
  the right edge over D's sliver in the A,B camera (moved to x 50, y 10).
- Voice (edge-tts, `--rate=-4%`, workdir `.cache/voice`, retried in a background loop through
  `NoAudioReceived` rate-limit streaks — finished sentences are cached): EN `en-US-AndrewMultilingualNeural`
  120.2 s, FR `fr-FR-RemyMultilingualNeural` 132.2 s, 30 sentences each, **words = exact** in both timing
  files (edge-tts WordBoundary timings). All 17 anchors re-verified against the real timing words in both
  languages (engine `findWords` semantics), including FR `un#1` (the "un" of « Onze moins dix donne un. »,
  not the "une" of sentence 21) and `toucher#0`.
- Pre-reveal verified on the real timings: q0 pauses at 25.25 s (EN) / 26.34 s (FR), inside the designed
  gap between slide 7 sentence 2 (ends 24.75 / 25.84) and the C-on-M2 reveal sentence 3 (starts 28.23 /
  29.86); q1 pauses at 44.63 s (EN) / 51.13 s (FR), inside the gap between slide 8 sentence 2 (ends 44.13 /
  50.63) and the rule sentence 3 (starts 47.62 / 54.64).
- Final pages (`docs/lessons/part-2`, `docs/fr/lessons/part-2`, with FR/EN + ZH subtitles):
  check_lesson.py **0 errors, 0 warnings** both languages; claims 2/2 (A–B gap 1 < 2, B–D gap 3 vs 2);
  pattern data all equal (5 checks, 1 marker, dataDiffer 0); checkpoints at 25.2 / 44.6 / 117.2 s (EN) and
  26.3 / 51.1 / 128.6 s (FR); script per frame 95 % under 1.2 ms on a CPU slowed 6×.
- Checkpoint UX (Playwright on both built pages): each of the 3 cards auto-pauses at exactly its `at`,
  pins visible with 3 option buttons + Skip/Continue, shows the instant EN/FR reply on click, fires its
  reaction (`pulse` C on q0's correct option, `pulse` A on q1's, `shake` D on the closing card's wrong
  option), keeps the audio paused, and Continue resumes cleanly with the asking state cleared; zero
  console errors in both languages.
- Players (`docs/lessons/index.html`, `docs/fr/lessons/index.html`): 2 parts each (EN 3.8 min, FR 4.1 min),
  titles from the titles files (all 5 part titles from `i18n/strings.py part_titles`), subpath-safe
  language links (`../fr/lessons/index.html` / `../../lessons/index.html`), back links to the lab pages,
  same storage key `lab03-pattern-lessons` as Part 1.
- Site: `build_site.py --repo ../eda-learning-lab03` rebuilt `docs/` (6.1 MB, lessons preserved, sentence
  check clean); served on :8090 with `serve.py`; `tools/test_site.py` → **161 checks, 0 failed**
  (EN 74, FR 74, static 13), including the part-2 checks: no console error, no failed request, 0 external
  requests, `window.__lesson.errors` empty, `pattern.dataDiffer = 0` (5 checks, 1 marker), subtitles menu
  with the other language + 中文, Sounds button, audio 200, player lists 2 of 5 parts. Server stopped
  afterwards (port 8090 free). Not committed, not pushed.
