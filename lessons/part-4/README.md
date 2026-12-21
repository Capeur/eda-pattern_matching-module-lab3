# Lab 03 (learn_pattern_matching · module01-03-single-layer-edge-pair) — Part 4 "Traps and the trade-off", scene `pattern`

Transcript slides 18–23, 28 sentences in each language (EN / FR / ZH carry the same sentences per slide,
checked by `tools/check_sentences.py`). One storyboard drives EN and FR; ZH is subtitles-only
(`subs_build.py` against the EN timing). Data: `data/tiny-patterns.json`, the Lab 03 checker's `--json`
(`single_layer_edge_pair_check.py --json`) with `rules` scoped to **min_space only** — the N+1 ban
(CURRICULUM_MAP.md, Lab 03 row): no `min_width` / `min_enclosure` in the data, no `width` timeline key,
no width claim, so the engine derives only the single space marker {A,B} value 1 limit 2 and its both-ways
marker check passes.

Part 4 opens by answering Part 3's closing card ("No. V sits on the via layer, and A sits on M1.") with the
Part 3 marker back up (`initial.markers: 1`), then teaches the via-layer skip (S18), three traps — touching
(S19), equality (S20), the wrong edges (S21) — and the limit trade-off (S22), then closes on the limit-nine
guess answered by Part 5. The trap instances (touching P,Q; equality E,F) and the limit variants (four,
nine) are **not** in this dataset (one build holds one dataset — LESSON_PLANS.md Wishes 1–2), so S19–S24
are illustrated with headlines/tags/eq/one stamp only; their numbers are verified by
`tools/lab03-notes/stage3_facts.py`, not by scene claims.

## Curriculum gates (CURRICULUM_MAP.md, enforced in this storyboard)

- **(a) Intro bridge from Lab 02:** owned by Part 1; Part 4 opens with Part 3's answer, no re-teaching.
- **(b) Zero overlap:** the neighbor conditions and the marker schema (Lab 03-owned, taught in Parts 2–3)
  are recalled only inside question replies, never re-taught; no Lab 02 widget (shape/edge inspector,
  geometry stats) and no other lab's widget is rebuilt; the pair trace table / min_space slider stay in the
  browser lab (Part 5 points at them), not in this lesson.
- **(c) Handoff hook to Lab 04:** owned by Part 5 (the final part), not Part 4 — Part 4 closes on its
  pause-and-guess card (limit nine), answered by Part 5's first slide.
- **(d) N+1 ban:** space-only keys (`camera`, `focus`, `hl`, `edges`, `dim`, `markers`; `gap`/`width`
  unused); D's thinness is never flagged, measured or explained (no `width` key, no width claim, Width bench
  mode stays unused — Lab 04's reveal); no scanline, emit/count, enclosure or cross-layer content; the
  closing card's replies defer the count to Part 5 and never mention width.

## Checkpoints (v5.3 `questions` + legacy `question`)

- **Mid-part Pause & Predict q0** (`questions[0]`, card overlay `{"type": "question", "q": 0}`): auto-pauses
  at `@touchEnd+0.5` — after slide 19 sentence 1 ("Now three traps, and the first is touching." /
  « Maintenant trois pièges, et le premier est le contact. »), **before** sentences 7–11 walk through the
  touching trap and deliver the verdict ("Zero is less than two, so touching breaks the rule."). A designed
  3.0 s pause (`pauses` on `@touchEnd`, edge end) carries the card in both languages; the scene dims to
  0.25 under the card (dim key at `@touchEnd-0.2`, back to 1 at `@exactly19`, slide 19 sentence 2).
  3 options, instant EN/FR replies, Skip/Continue. No reaction anim: the trap shapes are not in this
  dataset (plan rule), and a ring on a canonical shape would misattribute the trap.
- **Mid-part Pause & Predict q1** (`questions[1]`, card overlay `{"type": "question", "q": 1}`): auto-pauses
  at `@equalEnd+0.5` — after slide 20 sentence 1 ("The second trap is equality." / « Le deuxième piège est
  l'égalité. »), **before** sentence 2 states the verdict ("A gap exactly equal to the limit passes.").
  Designed 3.0 s pause on `@equalEnd` (edge end); dim 0.25 under the card, back to 1 at `@exactly20`
  (slide 20 sentence 2). Added beyond the Stage 3 plan (which listed only q0) — one checkpoint per trap
  idea, mirroring Part 3's one-per-idea rationale; the Stage 5b spec allows 1–2. Same no-reaction rule.
- **Closing question** (legacy `question`, card overlay without `q`): at `slide:23:end+0.3`, the
  transcript's own "Pause and guess" — at a limit of nine, how many markers does M1 get? Answered by
  Part 5. The correct option carries the plan's `pulse` reaction on `"D"`.
- All three cards sit in designed pauses so the auto-pause never cuts a sentence (Parts 1–3 precedent);
  the card windows run from each question's `at` to the next sentence's key word, and the scene is dimmed
  to 0.25 under every card so no card covers a shape (dimmed layers are excluded from the checker's
  collision test).

## Deviations from the Stage 3 plan (LESSON_PLANS.md), all for the binding pre-reveal / collision / rhythm rules

1. **q0 anchored at `@touchEnd+0.5`** (end of slide 19 sentence 1, inside a designed 3.0 s pause) instead
   of mid-sentence at `@traps` — the auto-pause must not cut a sentence (Parts 2–3 precedent). Same text,
   options and replies as the plan.
2. **q1 added** at the equality trap (see above); the plan listed only q0.
3. **Focus strategy rewritten for collision-free text.** The plan's `@via focus: "M1"` would ghost V to
   22 % while sentence 2 discusses it, and restoring `focus: "all"` at `@Different` lets C's sliver
   collide with the top-band text in the `A` camera. Shipped: `focus: ["M1","VIA"]` at `@via` (V and A
   stay lit, only M2's C dims) kept through S18, then `focus: "M1"` from `@traps` on — the rest of the
   part is entirely about M1 gaps, and dimmed layers are excluded from the checker's collision test, so
   the top band stays free for headlines, tags and the stamp. This also matches Part 5's `initial`
   (chip + M1) for a seamless handoff.
4. **S21 zoom added**: `@vertical` (slide 21 sentence 2, "The gap runs between the facing vertical
   edges.") moves the camera to `A,B` with `edges: ["A:right","B:left"]` — the plan kept the chip camera
   through S21, which left ~55 s on one shot (design rule: the picture changes every 5–10 s). One zoom
   per slide; focus stays M1 (no no-op key).
5. **S22 camera written `chip`** (at `@limit`) instead of the plan's `camera: "A,B"`: in the `A,B` shot D
   is a 2 % sliver at the right edge, but sentence 24 says "B and D now break too" and sentence 27 says
   "all three gaps on M1" — all three M1 shapes must be visible for the `@four` rings
   `hl: ["A","B","D"]`. `edges: []` clears the S21 edge highlight there.
6. **Overlay types/positions adjusted for the checker's collision model** (found by draft-check
   iteration): the `stamp` type is a rotated 6cqw banner whose bounding box is ~39 % of the stage tall,
   and a `tags` grid measures its whole layout area (including not-yet-visible items) — so the plan's
   stamps at S19/S21 and the 3-item S18 tags collided with C, A and the headlines. Shipped: S18 tags
   split into a 2-item grid at (62, 0) plus a single `tag` at (3, 13) for "via has no space rule:
   skipped"; S19's "marker, gap zero" and S21's "not the corners" became single `tag`s at (3, 14); S20's
   "strict <" kept as the part's one `stamp`, moved to (3, 20) where its rotated bbox fits between the
   headline and the shapes; S19/S22 tag grids at (62, 4); FR tag text shortened ("zéro sous deux :
   infraction") to stay on one line.
7. **Anchor `#n` fixes** (substring semantics, found by draft-check iteration): `equal#1` / `égal#1`
   (bare `equal` / `égal` matches inside "equality" / "l'égalité" of sentence 12 first), `four#0` /
   `quatre#0`, `zero#0` / `zéro#0`, `touching#0` / `contact#0` (edge end = end of sentence 6 / 12).
8. **Closing**: dim 0.25 at `slide:23` per the plan, plus `markers: 0` there — the A,B marker badge
   rendered exactly over the bigq text on the contact sheet (same bug Part 3 fixed at its `@via`); the
   counter hides with it, so the closing card's "how many markers at nine?" is not answered by a stale
   "1". The bigq runs `@gaps` → `slide:23:end` (Part 3 showed its bigq from the setup sentence's key
   word, same pattern); the closing card at `slide:23:end+0.3` inside the 3.0 s tail. Part 5's
   `initial` re-shows the marker (`markers: 1`), same re-show pattern as Part 3 → 4.

## Scenes (anchor words EN / FR)

| Slide | Scene | Main changes |
|---|---|---|
| 18 | The answer | initial camera `chip` + focus all + markers 1; headline "Different layers never **pair**"; on *via* camera `A` + focus `[M1,VIA]` + hl `[V,A]` + tag "V: via layer"; on *M1* tag "A: M1"; on *Different* hl cleared; on *skipped* tag "via has no space rule: skipped" |
| 19 | Trap one: touching | on *traps* camera `chip` + focus `M1` (C,V dim for the rest of the part); headline; **q0 card** in the designed pause after *touching#0 / contact#0* (edge end); dim back on *exactly / exactement* (S2); tags "gap zero" on *zero#0 / zéro#0* (S9), "zero is under two: violation" on *less / plus petit* (S10); tag "marker, gap zero" on *marker / marqueur* (S11) |
| 20 | Trap two: equality | headline; **q1 card** in the designed pause after *equality / égalité* (edge end, S12); dim back + eq "two = two: pass" on *equal#1 / égal#1* (S13); stamp "strict <" on *strict / stricte* (S14) |
| 21 | Trap three: wrong edges | headline; on *vertical / verticaux* (S18) camera `A,B` + amber edges `A:right`, `B:left`; tag "not the corners" on *corners / coins* (S19) |
| 22 | The trade-off | on *limit / limite* (S21) camera `chip` + edges cleared; headline; on *four#0 / quatre#0* (S23) hl `[A,B,D]` + tag "limit four: A,B break"; on *three / trois* (S24) tag "B,D break too"; on *makes / fait* (S25) tag "two markers" |
| 23 | Pause and guess | dim 0.25 + markers 0 at slide start; bigq "Limit nine: how many markers?" from *gaps / écarts* (S27); closing card at `slide:23:end+0.3` |

## Commands (from the site repo root, teacher clone at ../eda-learning-lab03)

```bash
SK=~/.vibe/skills/lesson-animator; PY=/home/capeur/eda-venv/bin/python; unset LD_LIBRARY_PATH
# data (space-only, N+1 ban)
$PY ../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/examples/single_layer_edge_pair_check.py --json > lessons/part-4/data/tiny-patterns.json
# draft timing (silent) + draft pages
for L in en fr; do
  $PY $SK/scripts/draft_timing.py --transcript <transcript-$L> --slides 18-23 --lang $L --storyboard lessons/part-4/storyboard.json --repo ../eda-learning-lab03 --out-audio build/lessons/part-4/draft-$L.m4a --out-timing build/lessons/part-4/draft-timing-$L.json
  $PY $SK/scripts/build_lesson.py --storyboard lessons/part-4/storyboard.json --timing build/lessons/part-4/draft-timing-$L.json --audio build/lessons/part-4/draft-$L.m4a --lang $L --out build/lessons/part-4/draft-$L --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-4/data/tiny-patterns.json
done
$PY $SK/scripts/check_lesson.py build/lessons/part-4/draft-en/index.html build/lessons/part-4/draft-fr/index.html --sheets build/lessons/part-4/check-draft
# voice (edge-tts; retried in a loop — the service rate-limits bursts; finished sentences are cached in .cache/voice)
$PY $SK/scripts/voice_build.py --transcript <transcript-en> --slides 18-23 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --storyboard lessons/part-4/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-4/lesson-en.m4a --out-timing build/lessons/part-4/timing-en.json
$PY $SK/scripts/voice_build.py --transcript i18n/fr/module01-03-single-layer-edge-pair/transcript.md --slides 18-23 --lang fr --voice fr-FR-RemyMultilingualNeural --rate=-4% --storyboard lessons/part-4/storyboard.json --repo ../eda-learning-lab03 --workdir .cache/voice --out-audio build/lessons/part-4/lesson-fr.m4a --out-timing build/lessons/part-4/timing-fr.json
# ZH subtitles + final pages (EN voice + FR/ZH subs; FR voice + EN/ZH subs)
$PY $SK/scripts/subs_build.py --transcript i18n/zh/module01-03-single-layer-edge-pair/transcript.md --slides 18-23 --lang zh --against build/lessons/part-4/timing-en.json --out build/lessons/part-4/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-4/storyboard.json --timing build/lessons/part-4/timing-en.json --audio build/lessons/part-4/lesson-en.m4a --lang en --out docs/lessons/part-4 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-4/data/tiny-patterns.json --subs fr=build/lessons/part-4/timing-fr.json --subs zh=build/lessons/part-4/subs-zh.json
$PY $SK/scripts/build_lesson.py --storyboard lessons/part-4/storyboard.json --timing build/lessons/part-4/timing-fr.json --audio build/lessons/part-4/lesson-fr.m4a --lang fr --out docs/fr/lessons/part-4 --fonts site_src/fonts --storage-key lab03-pattern-lesson-speed --data lessons/part-4/data/tiny-patterns.json --subs en=build/lessons/part-4/timing-en.json --subs zh=build/lessons/part-4/subs-zh.json
$PY $SK/scripts/check_lesson.py docs/lessons/part-4/index.html docs/fr/lessons/part-4/index.html --sheets build/lessons/part-4/check-final
# players + site (same config as Parts 1-3; titles files list all 5 part titles from i18n/strings.py)
$PY $SK/scripts/build_player.py --lessons docs/lessons --lang en --heading "Single-layer edge-pair (space)" --eyebrow "Lab 03 · animated lessons" --other fr=../fr/lessons/index.html --back ../index.html --back-label "Back to the lab page" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Open the browser lab" --storage-key lab03-pattern-lessons --titles build/lessons/part-4/titles-en.json
$PY $SK/scripts/build_player.py --lessons docs/fr/lessons --lang fr --heading "Paire de bords sur une couche (espace)" --eyebrow "Lab 03 · leçons animées" --other en=../../lessons/index.html --back ../index.html --back-label "Retour à la page du lab" --next-url ../tools/single-layer-edge-pair/index.html --next-label "Ouvrir le lab dans le navigateur" --storage-key lab03-pattern-lessons --titles build/lessons/part-4/titles-fr.json
$PY build_site.py --repo ../eda-learning-lab03
$PY $SK/scripts/serve.py docs 8090 &   # then: $PY tools/test_site.py; kill the server
```

`<transcript-en>` = `../eda-learning-lab03/courses/learn_pattern_matching/module01-03-single-layer-edge-pair/transcript.md`;
`<transcript-fr>` = `i18n/fr/module01-03-single-layer-edge-pair/transcript.md` (this repo).
The voice retry loop is `build/lessons/part-4/retry_voice_bg.sh`; anchor verification on the real timing
words is `build/lessons/part-4/verify_timing_anchors.py <timing.json> <lang>`.

## Results (2026-12-21)

- Draft timing (silent): EN 96.1 s, FR 110.1 s, 28 sentences each; check_lesson.py **0 errors,
  0 warnings** both languages after two iteration rounds: (1) the first layout put the plan's stamps and
  3-item tag grids over node C / node A / the headlines — the `stamp` type is a rotated 6cqw banner
  (~39 % of the stage tall bbox) and a `tags` grid measures its whole layout area, so the overlays were
  re-typed/re-positioned (deviation 6) and the focus strategy rewritten (deviation 3); (2) the A,B marker
  badge rendered over the closing bigq text — fixed with `markers: 0` at `slide:23` (deviation 8).
  Contact sheets of both languages inspected after each round.
- Voice (edge-tts, `--rate=-4%`, workdir `.cache/voice`, run through `retry_voice_bg.sh` — the service
  rate-limited bursts with `NoAudioReceived` streaks; finished sentences are cached): EN
  `en-US-AndrewMultilingualNeural` **111.9 s**, FR `fr-FR-RemyMultilingualNeural` **122.2 s**, 28
  sentences each, **words = exact** in both timing files (edge-tts WordBoundary timings). All 22 anchors
  re-verified against the real timing words in both languages with `verify_timing_anchors.py` (engine
  `findWords` semantics), including the `#n` anchors (`equal#1`/`égal#1`, `four#0`/`quatre#0`,
  `zero#0`/`zéro#0`, `touching#0`/`contact#0`) and the edge-end anchors `touchEnd`/`equalEnd`.
- Pre-reveal verified on the real timings: q0 pauses at 20.1 s (EN) / 21.7 s (FR), inside the designed
  gap between slide 19 sentence 1 (ends 19.6 / 21.2) and sentence 2 (starts 23.0 / 25.2), before the
  touching verdict (sentences 10–11); q1 pauses at 45.2 s / 49.7 s, inside the gap between slide 20
  sentence 1 (ends 44.7 / 49.3) and sentence 2 (starts 48.1 / 53.3), before "equality passes" is stated;
  the closing card pauses at 108.8 s / 118.6 s, inside the 3.0 s tail (durations 111.9 / 122.2).
- Final pages (`docs/lessons/part-4`, `docs/fr/lessons/part-4`, with FR/EN + ZH subtitles):
  check_lesson.py **0 errors, 0 warnings** both languages; claims 4/4 (A–B gap 1, B–D gap 3, A–D gap 8
  vs limit 2, 1 marker); pattern data all equal (5 checks, 1 marker, dataDiffer 0); checkpoints at
  20.1 / 45.2 / 108.8 s (EN) and 21.7 / 49.7 / 118.6 s (FR); script per frame 95 % under 1.2 ms on a CPU
  slowed 6×. Contact sheets of both languages inspected: top-band text clear of every shape in every
  camera, stamp clear of headline and shapes, bigq and closing card free of the marker badge.
- Players (`docs/lessons/index.html`, `docs/fr/lessons/index.html`): 4 parts each (EN 7.6 min, FR 8.2 min),
  titles from the titles files (all 5 part titles from `i18n/strings.py part_titles`), subpath-safe
  language links (`../fr/lessons/index.html` / `../../lessons/index.html`), back links to the lab pages,
  same storage key `lab03-pattern-lessons` as Parts 1–3.
- Site: `build_site.py --repo ../eda-learning-lab03` rebuilt `docs/` (10.7 MB, lessons preserved, sentence
  check clean: 142 sentences per language); served on :8090 with `serve.py`; `tools/test_site.py` →
  **185 checks, 0 failed** (EN 86, FR 86, static 13), including the part-4 checks: no console error, no
  failed request, 0 external requests, `window.__lesson.errors` empty, `pattern.dataDiffer = 0` (5 checks,
  1 marker), subtitles menu with the other language + 中文, Sounds button, audio 200, player lists 4 of 5
  parts. Server stopped afterwards (port 8090 free). Not committed, not pushed.
