# Lab 03 (learn_pattern_matching · module01-03-single-layer-edge-pair) — Part 5 "Your turn, and what comes next", scene `pattern`

Transcript slides 24–29, 29 sentences in each language (EN / FR / ZH carry the same sentences per slide,
checked by `tools/check_sentences.py`). One storyboard drives EN and FR; ZH is subtitles-only
(`subs_build.py` against the EN timing). Data: `data/tiny-patterns.json`, the Lab 03 checker's `--json`
(`single_layer_edge_pair_check.py --json`) with `rules` scoped to **min_space only** — the N+1 ban
(CURRICULUM_MAP.md, Lab 03 row): no `min_width` / `min_enclosure` in the data, no `width` timeline key,
no width claim, so the engine derives only the single space marker {A,B} value 1 limit 2 and its both-ways
marker check passes.

Part 5 opens by answering Part 4's closing card ("Three. The gaps on M1 are one, three and eight."), then
walks the limit-one counterpart (S24), the browser lab (S25), the slider and trace table (S26), the Python
track (S27), the rule recap (S28), and closes with the Lab 04 handoff hook (S29) answered by the part's own
closing card. The hypothetical numbers (limit nine → three markers, limit one → no pair breaks, the
touching example's gap zero) are **not** in this dataset (one build holds one dataset — LESSON_PLANS.md
Wishes 1–2), so they live in headlines/tags/cards only and are verified by
`tools/lab03-notes/stage3_facts.py`, not by scene claims.

## Curriculum gates (CURRICULUM_MAP.md, enforced in this storyboard)

- **(a) Intro bridge from Lab 02:** owned by Part 1; Part 5 opens with Part 4's answer, no re-teaching.
- **(b) Zero overlap:** the neighbor conditions, gap measurement, marker schema, touching and equality
  (Lab 03-owned, taught in Parts 2–4) are recalled once in the S28 recap — this lab's own transcript
  content (idea map: "taught once, recalled once in S28"), never another lab's prerequisites; no Lab 02
  widget (shape/edge inspector, geometry stats) and no other lab's widget is rebuilt; the browser-lab
  widgets (gap measurer, min_space slider, pair trace table) are pointed at by the S25–S26 narration, not
  rebuilt in the lesson.
- **(c) Handoff hook to Lab 04:** owned by this final part — S29 ("But a single shape can break a rule all
  by itself. How thin is too thin? Lab 04 measures each region's smallest extent.") plus the closing card
  whose correct option/reply name the hook and nothing more.
- **(d) N+1 ban:** space-only keys (`camera`, `focus`, `hl`, `gap`, `dim`, `markers`; `width` unused); D's
  thinness is never flagged, measured or explained (no `width` key, no width claim, Width bench mode stays
  unused — Lab 04's reveal); no scanline, emit/count, enclosure or cross-layer content; the closing
  card's options stay inside the mandated hook (no area pitfall, no width numbers, no D thinness).

## Checkpoints (v5.3 `questions` + legacy `question`)

- **Mid-part Pause & Predict q0** (`questions[0]`, card overlay `{"type": "question", "q": 0}`): auto-pauses
  at `@s3End+0.5` — end of slide 24 sentence 3 ("All three are under nine, so all three pairs break." /
  « Les trois sont sous neuf, donc les trois paires cassent. »), inside a designed 3.0 s pause, **before**
  sentence 4 reveals the answer ("Lower the limit to one instead, and no pair breaks at all."). The card
  asks the limit-one prediction ("The limit drops to **one**. How many pairs break now?"); the correct
  option is "None: a gap of one equals the limit, and equality passes" — a strict-`<` recall check whose
  answer is not on screen (the dataset's limit is 2; no limit-one state is rendered). 3 options, instant
  EN/FR replies, Skip/Continue. No reaction anim: the limit-one state is hypothetical, not in this dataset
  (same rule as Part 4's trap cards). The scene dims to 0.25 under the card (dim key at `@s3End-0.2`, back
  to 1 at `@lower`); headline A ("Three markers at nine") ends at `@s3End+0.4` so no number-bearing
  headline is up during the card (checkpoint rule: never a question whose answer is written in the slide
  title right above the card).
- **Mid-part Pause & Predict q1** (`questions[1]`, card overlay `{"type": "question", "q": 1}`): the Stage 3
  plan's recap checkpoint, auto-pausing at `@rememberEnd+0.5` — end of the one-word sentence "Remember." /
  « Retenez. » (slide 28 sentence 20), inside a designed 3.0 s pause, **before** the recap sentences
  21–25. ("Which pair gets a marker on this chip?" — recall of Part 3's golden.) The plan's reactions are
  kept: correct "A and B" pops `marker:0` green (the canonical dataset's single marker, on screen since
  `@python`), wrong options shake `D` and `V`. Dim 0.25 under the card (`@rememberEnd-0.2`), back to 1 at
  `@neighbors`.
- **Closing question** (legacy `question`, card overlay without `q`): at `slide:29:end+0.3`, inside the
  3.0 s tail — the last part's card answers its own question, per the Stage 3 spec: "Space rules compare
  two shapes. But one shape can break a rule alone. **How thin is too thin?**" The correct option ("When
  its smallest extent is too small") and its reply deliver the Lab 04 handoff hook; the wrong options
  deflect to this lab's space rule and the touching trap. No reaction anim (the question is about Lab 04,
  not this chip). The scene is dimmed to 0.25 from `slide:29` (plan), which covers the card.
- All three cards sit in designed pauses so the auto-pause never cuts a sentence (Parts 1–4 precedent);
  check_lesson confirms the pauses are inside the audio, in order, ≥ 2.5 s apart.

## Deviations from the Stage 3 plan (LESSON_PLANS.md), all for the binding pre-reveal / collision / rhythm rules

1. **q0 added at slide 24** (the limit-one prediction between sentences 3 and 4); the plan listed only the
   `@Remember` checkpoint. The Stage 5b spec allows 1–2 mid-part checkpoints; Parts 2–4 all shipped two.
2. **q1 anchored at `@rememberEnd+0.5`** (edge-end anchor on the one-word sentence "Remember."/"Retenez.")
   instead of the plan's `@Remember` — `@Remember+0.5` would land mid-word and cut the sentence
   (Parts 1–4 precedent: cards sit at sentence ends inside designed pauses).
3. **`initial.markers: 0`** instead of the plan's 1: the plan's own `@python markers: 1` key would be a
   no-op under `initial.markers: 1`, and a stale limit-2 marker badge + counter would sit on screen during
   the hypothetical limit-nine/limit-one discussion (S24) — the same spoiler Part 4 fixed at its slide 23.
   Part 4 ended at `markers: 0`, so Part 5 opens clean and the badge + counter re-show at `@python`,
   synced with "Check that exactly one marker comes back." (slide 27 sentence 15).
4. **S24 headline split into two windows**: A "Three markers at nine" (start → `@s3End+0.4`) answers Part
   4's card over sentences 1–3; B "Limit one: no pair breaks" (`@lower` → slide:25) delivers sentence 4's
   reveal. The plan's single headline would sit above the q0 card carrying the number "three"; the plan's
   tag "limit one: no pair breaks" at `@Lower` is replaced by headline B (same words, headline position).
5. **hl via timeline keys only** (`@three+0.5` sets `hl: [A,B,D]`, `@browser` clears it) — same visual as
   the plan's `highlight` show window, matching shipped Part 4 (no `show` key). The `+0.5` shift clears the
   checker's "key too close to initial" warning (the part's first word is at 0.25 s; the hl move takes
   0.4 s).
6. **No counter show window**: the counter follows marker visibility by itself (shipped Part 4 precedent);
   it appears at `@python` with the marker re-show and stays through the recap.
7. **S28 vocab split into two grids** (3 items at (62,4), 2 items at (3,13)) with shortened FR item texts
   ("même couche et hauteur", "sous la limite", "écart zéro enfreint"): a single 5-item grid at (62,4)
   covered node C in EN and node D in FR (FR items wrap taller); the split keeps every grid clear of C
   (x 21–57 %, y 41–58 %) and D (x 71–75 %, y 58–84 %) in the chip camera with focus all.
8. **S5 accent tag added** ("the limit sets the strictness" at `@strict24`, (3,13)) — picture-change rhythm
   rule (design-rules.md: the picture changes every 5–10 s).
9. **Focus strategy**: M1 from the start (C and V dimmed, excluded from the checker's collision test)
   through S24–S27, then `focus: "all"` at `@remember` for the recap and the handoff (plan) — the S28
   grids were positioned against the lit C and D (deviation 7), so the plan's focus-all is kept.

## Scenes (anchor words EN / FR)

| Slide | Scene | Main changes |
|---|---|---|
| 24 | The answer | initial camera `chip` + focus M1 + markers 0; headline A "**Three** markers at nine"; on *three#0 / trois#0* +0.5 s hl rings A,B,D; on *gaps / écarts* tag "gaps: one, three, eight" (1.2 s sink pause); **q0 card** in the designed 3.0 s pause after *break#0 / casse#0* (edge end, S3); dim back + headline B "Limit one: **no pair** breaks" on *lower / baissez* (S4, 1.2 s sink pause); on *strict / stricte* (S5) tag "the limit sets the strictness" |
| 25 | Browser lab | on *browser / navigateur* (S6) camera `A,B` + gap measurement A,B (verdict badge) + hl cleared; headline "Your turn: the **browser lab**" with sub "{pick two facing edges@pick}" on *pick / choisissez* (S7) |
| 26 | Slider and table | on *drag / glisser* (S11) gap cleared + camera `chip`; headline "The slider and the **table**"; tags "drag the limit" on *drag* and "every candidate pair" on *trace / trace* (S12) |
| 27 | Python track | on *python / python* (S14) camera `A,B` + markers 1 (badge + counter re-show); headline "Your turn: the **Python track**" with sub "{one marker: A and B, gap one, limit two@should}" on *should / doit* (S16) |
| 28 | Remember | on *remember / retenez* (S20) camera `chip` + focus `all`; **q1 card** in the designed 3.0 s pause after *remember / retenez* (edge end); headline "**Remember**"; vocab grid 1 (Neighbors, Gap, Marker) at (62,4) from *neighbors / voisins* (S21), items on *measured / mesure* (S23) and *appears / apparaît* (S24); vocab grid 2 (Touching, Equality) at (3,13) on *touching#1 / contact* and *equality / égalité* (S25) |
| 29 | What comes next | dim 0.25 at slide start; headline "What comes **next**" with sub "{one shape can break a rule alone@single}" on *single / seule#0* (S27); closing card at `slide:29:end+0.3` |

## Commands (from the site repo root, teacher clone at ../eda-learning-lab03)

```bash
SK=~/.vibe/skills/lesson-animator; PY=/home/capeur/eda-venv/bin/python; unset LD_LIBRARY_PATH
# data (space-only, N+1 ban)
$PY ../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/examples/single_layer_edge_pair_check.py --json > lessons/part-5/data/tiny-patterns.json
# draft timing (silent) + draft pages
for L in en fr; do
  $PY $SK/scripts/draft_timing.py --transcript <transcript-$L> --slides 24-29 --lang $L --storyboard lessons/part-5/storyboard.json --repo ../eda-learning-lab03 --out-audio build/lessons/part-5/draft-$L.m4a --out-timing build/lessons/part-5/draft-timing-$L.json
  $PY $SK/scripts/build_lesson.py --storyboard lessons/part-5/storyboard.json --timing build/lessons/part-5/draft-timing-$L.json --audio build/lessons/part-5/draft-$L.m4a --lang $L --out build/lessons/part-5/draft-$L --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-5/data/tiny-patterns.json
done
$PY $SK/scripts/check_lesson.py build/lessons/part-5/draft-en/index.html build/lessons/part-5/draft-fr/index.html --sheets build/lessons/part-5/check-draft
# voice (edge-tts; retried in a loop — the service rate-limits bursts; finished sentences are cached in .cache/voice)
$PY $SK/scripts/voice_build.py --transcript <transcript-en> --slides 24-29 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --storyboard lessons/part-5/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-5/lesson-en.m4a --out-timing build/lessons/part-5/timing-en.json
$PY $SK/scripts/voice_build.py --transcript i18n/fr/module01-03-single-layer-edge-pair/transcript.md --slides 24-29 --lang fr --voice fr-FR-RemyMultilingualNeural --rate=-4% --storyboard lessons/part-5/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-5/lesson-fr.m4a --out-timing build/lessons/part-5/timing-fr.json
# ZH subtitles + final pages (EN voice + FR/ZH subs; FR voice + EN/ZH subs)
$PY $SK/scripts/subs_build.py --transcript i18n/zh/module01-03-single-layer-edge-pair/transcript.md --slides 24-29 --lang zh --against build/lessons/part-5/timing-en.json --out build/lessons/part-5/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-5/storyboard.json --timing build/lessons/part-5/timing-en.json --audio build/lessons/part-5/lesson-en.m4a --lang en --out docs/lessons/part-5 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-5/data/tiny-patterns.json --subs fr=build/lessons/part-5/timing-fr.json --subs zh=build/lessons/part-5/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-5/storyboard.json --timing build/lessons/part-5/timing-fr.json --audio build/lessons/part-5/lesson-fr.m4a --lang fr --out docs/fr/lessons/part-5 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-5/data/tiny-patterns.json --subs en=build/lessons/part-5/timing-en.json --subs zh=build/lessons/part-5/subs-zh.json
$PY $SK/scripts/check_lesson.py docs/lessons/part-5/index.html docs/fr/lessons/part-5/index.html --sheets build/lessons/part-5/check-final
# players + site (same config as Parts 1-4; titles files list all 5 part titles from i18n/strings.py)
$PY $SK/scripts/build_player.py --lessons docs/lessons --lang en --heading "Single-layer edge-pair (space)" --eyebrow "Lab 03 · animated lessons" --other fr=../fr/lessons/index.html --back ../index.html --back-label "Back to the lab page" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Open the browser lab" --storage-key lab03-pattern-lessons --titles build/lessons/part-5/titles-en.json
$PY $SK/scripts/build_player.py --lessons docs/fr/lessons --lang fr --heading "Paire de bords sur une couche (espace)" --eyebrow "Lab 03 · leçons animées" --other en=../../lessons/index.html --back ../index.html --back-label "Retour à la page du lab" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Ouvrir le lab dans le navigateur" --storage-key lab03-pattern-lessons --titles build/lessons/part-5/titles-fr.json
$PY build_site.py --repo ../eda-learning-lab03
$PY $SK/scripts/serve.py docs 8090 &   # then: $PY tools/test_site.py; kill the server
```

`<transcript-en>` = `../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/transcript.md`;
`<transcript-fr>` = `i18n/fr/module01-03-single-layer-edge-pair/transcript.md` (this repo).
The voice retry loop is `build/lessons/part-5/retry_voice_bg.sh`; anchor verification on the real timing
words is `build/lessons/part-5/verify_timing_anchors.py <timing.json> <lang>`.

## Results (2026-12-21)

- Draft timing (silent): EN 108.4 s, FR 126.2 s, 29 sentences each; check_lesson.py **0 errors,
  0 warnings** both languages after two iteration rounds: (1) the plan's single 5-item vocab grid covered
  node C (EN) / node D (FR) and the two side-by-side grids overlapped each other — split into two grids
  with shortened FR texts (deviation 7); the `hl` key on the part's first word warned "too close to
  initial" — shifted to `@three+0.5` (deviation 5). Contact sheets of both languages inspected after each
  round: top-band text clear of every shape in every camera, cards centered over the dimmed scene, marker
  badge + counter synced with the `@python` re-show, vocab grids clear of C and D.
- Voice (edge-tts, `--rate=-4%`, workdir `.cache/voice`, run through `retry_voice_bg.sh` — the service
  rate-limited bursts with `NoAudioReceived` streaks for ~25 min; finished sentences are cached and the
  loop cleared every streak without intervention): EN `en-US-AndrewMultilingualNeural` **124.6 s**, FR
  `fr-FR-RemyMultilingualNeural` **136.0 s**, 29 sentences each, **words = exact** in both timing files
  (edge-tts WordBoundary timings). All 19 anchors re-verified against the real timing words in both
  languages with `verify_timing_anchors.py` (engine `findWords` semantics), including the `#n` anchors
  (`three#0`/`trois#0`, `break#0`/`casse#0`, `touching#1`/`contact`, `seule#0`) and the edge-end anchors
  `s3End`/`rememberEnd`.
- Pre-reveal verified on the real timings: q0 pauses at 11.1 s (EN) / 10.6 s (FR), inside the designed gap
  between slide 24 sentence 3 (ends ~11.0 / ~10.1) and sentence 4 (starts 14.0 / 14.1), before the
  limit-one verdict; q1 pauses at 83.8 s / 91.6 s, inside the gap between "Remember."/"Retenez." (ends
  ~83.3 / ~91.1) and the recap sentence 21 (starts 87.6 / 95.6); the closing card pauses at 121.5 s /
  132.4 s, inside the 3.0 s tail (durations 124.6 / 136.0).
- Final pages (`docs/lessons/part-5`, `docs/fr/lessons/part-5`, with FR/EN + ZH subtitles):
  check_lesson.py **0 errors, 0 warnings** both languages; claims 4/4 (A–B gap 1, B–D gap 3, A–D gap 8
  vs limit 2, 1 marker); pattern data all equal (5 checks, 1 marker, dataDiffer 0); checkpoints at
  11.1 / 83.8 / 121.5 s (EN) and 10.6 / 91.6 / 132.4 s (FR); script per frame 95 % under 1.1 ms on a CPU
  slowed 6×. Contact sheets of both languages inspected: top-band text clear of every shape in every
  camera, the S25 gap measurement ("gap 1 · min space 2") renders between A and B in the `A,B` shot, cards
  centered over the dimmed scene, marker badge + counter synced with the `@python` re-show, vocab grids
  clear of C and D.
- Players (`docs/lessons/index.html`, `docs/fr/lessons/index.html`): **5 parts each** (EN 9.6 min, FR
  10.5 min), titles from the titles files (all 5 part titles from `i18n/strings.py part_titles`),
  subpath-safe language links (`../fr/lessons/index.html` / `../../lessons/index.html`), back links to the
  lab pages, same storage key `lab03-pattern-lessons` as Parts 1–4.
- Site: `build_site.py --repo ../eda-learning-lab03` rebuilt `docs/` (13.3 MB, lessons preserved, sentence
  check clean: 142 sentences per language); served on :8090 with `serve.py`; `tools/test_site.py` →
  **197 checks, 0 failed** (EN 92, FR 92, static 13), including the part-5 checks: no console error, no
  failed request, 0 external requests, `window.__lesson.errors` empty, `pattern.dataDiffer = 0` (5 checks,
  1 marker), subtitles menu with the other language + 中文, Sounds button, audio 200, player lists 5 of 5
  parts. Server stopped afterwards (port 8090 free). Not committed, not pushed.
