# HOW_IT_WAS_MADE — eda-pattern_matching-module-lab3 (learn_pattern_matching Lab 03, single-layer edge-pair / min-space)

Built 2026-12-21 by the auto-lab pipeline (Full-Auto) for course `learn_pattern_matching`,
module `module01-03-single-layer-edge-pair`, tool `single-layer-edge-pair`, Lab 03 (website crumb
`data-lab-crumb` verified), scene `pattern` (lesson-animator v5.9, new scene built for this run).
Joint run with Lab 04 (`eda-pattern_matching-module-lab4`) after one combined Gate 0; this file
covers Lab 03 only. Teacher clone `eda-learning-lab03` was never committed or pushed.

## 1. Skill & Engine Provenance

- `~/.vibe/skills` git commit at build time: **`e3e0e1329a44c7997208f572fdc4496dc154e64e`**
  (Step 7 commit of this lab; parent commits: `792a0d0` SKILL.md description fix,
  `1c7c546` lesson-animator 5.9 pattern scene, `c28c1ac` pre-run baseline).
- auto-lab gate version: standing gates as of 2026-12-15 plus the 2026-12-21 pre-flight checks
  (prompt-quoting scanner, skill-description limit, MAX_TURNS=120 guidance) added by this lab's
  Step 7 — see `~/.vibe/skills/auto-lab/SKILL.md` "Pre-flight checks".
- lesson-animator **`VERSION = "5.9"`** (`~/.vibe/skills/lesson-animator/scripts/build_lesson.py`),
  scene `pattern` added in commit `1c7c546` specifically for DRC layout pattern-matching labs.
- Voices: Edge TTS `en-US-AndrewMultilingualNeural` (EN) / `fr-FR-RemyMultilingualNeural` (FR) /
  **`zh-CN-YunxiNeural` (ZH)** at `--rate=-4%`, word-exact WordBoundary timings, resumable
  per-sentence cache in `build/voice/{en,fr,zh}` (site repo `.cache/voice/`); ZH transcript under
  `i18n/zh/module01-03-single-layer-edge-pair/` with EN=FR=ZH sentence parity (142 each).
- Curriculum boundaries: `tools/pattern_matching-synthesis/CURRICULUM_MAP.md` (written as the
  combined Gate 0 boundary map for the joint Lab 03+04 run; injected into stage prompts by the
  runner's MAP_READ mechanism).

## 2. Phase-1 Audit Findings (Gate 0 — read-only, 2026-12-21)

Full reports: `tools/lab03-notes/GATE0_AUDIT.md` (+ `tools/lab04-notes/GATE0_AUDIT.md`),
evidence `tools/lab03-notes/GATE0_PARITY_DUMPS/`, probe scripts now reusable at
`~/.vibe/skills/auto-lab/scripts/gate0-harness/`.

**JS-vs-Python parity probes (canonical `tiny_patterns.json`, chip 24×16, shapes A/B/D on M1,
C on M2, V on VIA):** 0 DELTA on all match outputs — `matchSpace(M1)` = 1 marker {A,B} value 1
limit 2, `matchSpace(M2)` = [], `matchWidth()` = 1 marker on D value 1 limit 3, identical ordered
lists. 7 DELTAs found and dispositioned: (1) `GOLDENS.scan_events_m1` JS=6 vs PY=12 — the Python
constant is wrong (its own function returns 6; Lab 05 transcript says 6; flagged for the Lab 05
build, does not block Lab 03); (2-4) JS GOLDENS missing `interaction_pairs`,
`region_enclosure_ok_m1/fail_m2`; (5) JS `geometryStats` missing `areas/widths/heights`;
(6-7) float-coordinate value DELTAs (Python `int()` truncation 1.75→1, 2.75→2; verdicts parallel
for integer limits; canonical JSON is integer-only → latent; Stage 2 decided integer-only input,
non-integer rejected with exit 1). Structural risk noted: the JS core hardcodes
STARTER/RULES/CHIP/GOLDENS and never reads the JSON (verified field-identical today; the Stage 2
checker diffs JS constants vs JSON on every `--vs-node` run).

**Edge-case probes (both cores, synthetic instances) — all identical:** x-touching (gap 0)
VIOLATES in both (0 < min_space); y-touching only is NOT a neighbor (strict projection overlap);
min(w,h) exactly equal to limit PASSES (strict `<`); marker shapes ordered `[left,right]` by x0;
marker list in input pair order (i<j); cross-layer pairs never formed; layer without a rule → [].
The misleading helper name `projects_overlap_x` (tests Y intervals) has identical semantics in
both twins.

**Anti-gaming audit (headless Playwright, upstream tools):** **8/8 challenges auto-passed on both
upstream tools** with zero genuine learner edits (Start+Check and full click-through); load-only
0/8 (Check disabled until Start — the one working gate). Confirmed loopholes: `setup()` runs
`api.matchSpace()`/`matchWidth()` for the learner (7/8 challenges); the `golden` challenge tests
only a GOLDENS constant (passes with 0 markers); Lab 04's `sel` challenge `check()` calls
`api.setSelected("D")` (state-mutating check); `gap/limit/type` checks crash with uncaught
TypeError on empty markers (unguarded `getMarkers()[0]`).

**Curriculum boundary leaks (empirical):** Lab 03's upstream tool injected Lab 04–10 widgets —
`Match width` (flags D's thinness inside Lab 03!), `Scanline M1`, `Emit markers`, `Via check`,
`Interactions`, `Boolean and_not`, `Match engine` — and printed `GOLDENS: engine 3 (W1+S1+E1)` on
load. Lab 04's tool duplicated Lab 03's `Match space`. Transcript minor leak: Lab 03 slide 11
said "Next: single-layer region / enclosure" (enclosure is Lab 07's concept).

**Closure:** every confirmed issue was fixed in the rebuild and is verified by tests (Stage 4 log:
setup-runs-the-task, constant-checking, missing userActed gate, state-mutating checks, the
unguarded-index crash, the N+1 button injection incl. "Match width" flagging D's thinness, and the
engine-goldens metrics leak all closed; 5 tampered models incl. the upstream auto-pass pattern all
caught; N+1 ban grep clean outside the mandated handoff hook; transcript slide-11 wording fixed in
Stage 3).

## 3. Build Pipeline (exact commands)

All stages ran as fresh `vibe --workdir <dir> --auto-approve --max-turns 120 -p <prompt>` sessions
launched by `tools/run_lab.sh` (logs in `tools/lab03-notes/logs/`):

```
cd ~/Documents/3A/SJTU/VLSI_Mort/test2/tools
MAX_TURNS=120 ./run_lab.sh --course learn_pattern_matching \
  --module module01-03-single-layer-edge-pair --tool single-layer-edge-pair \
  --lab 03 --scene pattern            # stages 1-5 (run 1)
MAX_TURNS=120 ./run_lab.sh ... --from 5b   # stages 5b+6 (run 3, after fixes below)
```

- **Gate 0 (orchestrator + lab-engineer subagent):** `node probe_core.mjs <core.js> <json> <out>`,
  `probe_core.py <common_dir> <out>`, `diff_dumps.py <js> <py> <out>`, `antigame_probe.py`
  (headless Chromium via the venv Playwright) — read-only w.r.t. the clone.
- **Stage 1 (audit):** `lab-upgrade/scripts/audit_lab.py` + `lint_transcript.py`, golden
  cross-checks vs `platform/assets/pattern-matching-core.js` with node → module `UPGRADE_NOTES.md`.
- **Stage 2 (checker):** `examples/single_layer_edge_pair_check.py` (rules 1–8; `--show`, `--impl`,
  `--vs-node`, `--json` emitting the exact pattern-scene data format from
  `lesson-animator/reference/storyboard.md`, `--data`), 6 `ex_*.json` trap instances, 6
  `wrong/*.py` defective implementations, rewritten `EXAMPLES.md`/`quiz.json`/`CHECKLIST.md`/
  `README.md`, `assets/_demo.sh`.
- **Stage 3 (script):** `transcript.md` rewritten — 29 slides in 5 parts, 1,144 spoken words,
  lint 0 problems; `tools/lab03-notes/LESSON_PLANS.md` (pattern-scene keys only);
  `tools/lab03-notes/stage3_facts.py` recomputes every spoken number (57 PASS).
- **Stage 4 (browser lab):** `platform/tools/single-layer-edge-pair/` rebuilt as pure
  `single-layer-edge-pair-lab-model.js` + `single-layer-edge-pair-strings.js` (EN+FR same-shape) +
  UI on `createChallengeLab` — deliberately NOT `interactive-pattern-lab.js` (the N+1 injector).
  Learner artifact = recorded marker list (pick → measure → record); every check deep-equals the
  ordered learner list; `userActed` gate; 10 challenges + 5 pure-view widgets (min_space slider
  with live flip badge, pair trace table, match replay stepper, live rule checklist, hatched
  keep-out/excluded zones). Tests: `tests/test_model_vs_checker.py`, `tests/test_lab_playwright.py`.
- **Stage 5 (site):** site repo created from the `eda-placement-module-lab7` template
  (`git init -b main`); `build_site.py --repo <clone>` builds `docs/{,fr/,zh/}` trilingual shells
  (EN | FR | 中文 switcher, Light/Dark toggle on `localStorage["site-theme"]` with storage-event
  sync into iframes, wide lesson-player wrap); `tools/check_sentences.py` (EN=FR=ZH per slide);
  `tools/test_site.py` + `tools/test_lab_site.py` against `serve.py docs 8090`.
- **Stage 5b (animated lessons, 5 parts):** per part — `lessons/part-N/storyboard.json` (scene
  `pattern`, data = checker `--json` scoped to min_space only) → silent drafts
  (`draft_timing.py` + `build_lesson.py`) → `check_lesson.py` 0/0 → `voice_build.py` (edge-tts,
  cached retry loop through rate-limit streaks, `words=exact` verified) → `subs_build.py` (ZH) →
  final `docs/{,fr/}lessons/part-N` with `--subs` → `check_lesson.py` 0/0 → `build_player.py` →
  `build_site.py` → `test_site.py`. Mid-part Pause & Predict checkpoints placed pre-reveal
  (verified on real timings) with adaptive EN/FR voiced reactions and `cx.react` micro-animations.
- **Stage 6 (final):** clone boundary check, `build_site.py` rebuild, both suites re-run,
  `WHAT_CHANGED.md` + `ai-workflow/README.md` written, `UPGRADE_NOTES.md` moved to
  `tools/lab03-notes/`.
- **ZH layer completion (Gate 4 full bar, added after Stage 6 by a focused lab-localizer
  session):** the runner's original Stage 5/5b prompts only required ZH subtitles + transcript
  parity; the full bar (proven in `eda-global-routing-lesson06`) was added retroactively:
  ZH text + CJK anchors in all 5 storyboards (verified via `lessonlib.find_anchor_sentence` and a
  replica of the engine's word-token matcher against real ZH timings), ZH voice for all 5 main
  tracks (`zh-CN-YunxiNeural`, words=exact, 142 sentences, cached retry loop), 15 part pages
  rebuilt (`docs/{,fr,zh/}lessons/part-N`, each carrying the other two languages as `--subs`,
  recipe from `eda-global-routing-lesson06/scripts/build_lessons.sh`), 3 cross-linked players,
  ZH shell `docs/zh/index.html`, ZH lab `docs/zh/tools/single-layer-edge-pair/` with a same-shape
  ZH strings copy (`tools/strings_shape.mjs` passes on all three), EN | FR | 中文 switcher on all
  shells/players/labs (strict relative links; also fixed a pre-existing one-`../`-too-high player
  language-link bug that would 404 on a GitHub Pages subpath), and ZH checks added to
  `tools/test_site.py` / `tools/test_lab_site.py`. **Deviation (flagged, not faked):** this lab's
  adaptive reactions are anim-only in EN/FR (2.5 s auto-resume, no reaction audio clips), so there
  were no reaction clips to voice in ZH; adding ZH-only reaction audio would break
  `check_lesson.py`'s reaction-audio parity rule. The runner's Stage 5/5b prompts were patched to
  require the full trilingual bar natively for Lab 04 and future runs.

**Runner fixes made during this run (workspace `tools/run_lab.sh`):** MAP_READ/GATE0_READ prompt
injection (stages 2/3/4/5b and 1/2/4 respectively); Stage 2 prompt now points at the scene's
`--json` format doc; **line 258 quoting fix** — 12 bare inner double-quotes in the Stage 5b prompt
escaped (latent exit-127 bug, found via byte-count + scanner; scanner now shipped as
`~/.vibe/skills/auto-lab/scripts/check_runner_prompts.py`). One Stage 5 session hit its turn limit
during optional polish; the gate state was re-verified manually (all four gate commands exit 0),
documented in UPGRADE_NOTES.md, and the pipeline resumed at `--from 5b`.

## 4. Verification Evidence (exact commands and recorded counts)

| Check | Command | Result |
|---|---|---|
| Sentence parity | `~/eda-venv/bin/python -B tools/check_sentences.py` (site repo) | 29 slides; EN 142 = FR 142 = ZH 142 sentences; clean, exit 0 |
| Checker self-test | `python examples/single_layer_edge_pair_check.py` (module) | 69 PASS, 0 FAIL |
| JS-vs-Python parity | `python examples/single_layer_edge_pair_check.py --vs-node` | 87 PASS, **0 DELTA** (incl. JS-constants-vs-JSON diff) |
| Wrong implementations | `python examples/single_layer_edge_pair_check.py --impl wrong/*.py` | all 6 exit 1 (each defect caught surgically) |
| Spoken-facts check | `python tools/lab03-notes/stage3_facts.py` | 57 PASS, 0 FAIL |
| Lab model vs checker | `python platform/tools/single-layer-edge-pair/tests/test_model_vs_checker.py` | 161 PASS, 0 FAIL |
| Lab Playwright | `python platform/tools/single-layer-edge-pair/tests/test_lab_playwright.py` | 85 PASS, 0 FAIL (30 anti-gaming negatives, 10 positives incl. real canvas clicks, widget purity, FR smoke, 0 console errors) |
| Lesson pages (per part, EN+FR+ZH) | `python ~/.vibe/skills/lesson-animator/scripts/check_lesson.py docs/{,fr,zh}/lessons/part-N/index.html` | parts 1–5 × 3 languages (15 pages): **0 errors, 0 warnings** each; claims all-equal; pattern data all-equal (dataDiffer 0); words=exact all three voices (ZH: 142 sentences, 118.0/132.9/127.5/123.6/136.5 s) |
| Site suite (final, trilingual) | `python tools/test_site.py` (serve.py docs :8090) | **324 checks, 0 failed** (EN 99, FR 99, ZH 99, static 27; 5/5 parts ×3; part-1 auto-load; theme sync; trilingual switcher; subpath-safe links; 0 console errors) — independently re-run by the orchestrator, exit 0 |
| Lab site suite (final, trilingual) | `python tools/test_lab_site.py` | **261 ok, 0 FAIL** (EN/FR/ZH 87 each: 10 positive, 43 negative anti-gaming, page/metrics/widgets; 0/N on load/Start/Reset/reveal in all three languages) — independently re-run by the orchestrator, exit 0 |
| Lab strings shape | `node tools/strings_shape.mjs` × 3 copies | same shape (en, fr, zh) |
| Anti-gaming invariant | inside both suites | 0/N cleared on load, Start, Reset, reveal, and widget-only operation; positives pass only via genuine learner actions |
| Clone boundaries | `git -C eda-learning-lab03 status --porcelain` | changes only in the module dir and tool dir; nothing committed |

Stage 5b per-part site-suite progression (EN+FR at the time): 141 → 161 → 173 → 185 → 197 checks,
0 failed at every part; after the ZH layer completion the suite grew to **324 checks, 0 failed**
(EN/FR/ZH 99 each + 27 static). Total lesson audio: EN 577.7 s / FR 628.8 s / ZH 638.5 s across
5 parts (ZH: 118.0+132.9+127.5+123.6+136.5 s).

## 5. Skill Feedback Loop (Step 7)

Folded back into `~/.vibe/skills` in commit **`e3e0e1329a44c7997208f572fdc4496dc154e64e`**
("auto-lab Step 7 (learn_pattern_matching Lab 03): pre-flight checkers + Gate 0 harness + runner
conventions"):

1. **`auto-lab/scripts/check_runner_prompts.py`** (new) — pre-flight scanner for bare inner
   double-quotes in `run_lab.sh` PROMPT strings; would have caught the latent Stage 5b exit-127
   bug (validated against the pre-fix backup: 12 issues found, exit 1; fixed file: exit 0).
2. **`auto-lab/scripts/check_skill_descriptions.py`** (new) — enforces the 1024-char SKILL.md
   description limit; lesson-animator failed to load entirely at 1042 chars during the v5.9
   pattern-scene update (fixed in commit `792a0d0`, trimmed to 862).
3. **`auto-lab/scripts/gate0-harness/`** (new) — the reusable Gate 0/Gate 1 probe scripts
   (`probe_core.mjs`, `probe_core.py`, `diff_dumps.py`, `antigame_probe.py`) + README with the
   per-course adaptation guide, so future audits reuse instead of rewrite.
4. **`auto-lab/SKILL.md`** — new standing "Pre-flight checks" section (both scanners,
   MAX_TURNS=120 guidance, turn-limit recovery procedure, MAP_READ/GATE0_READ injection
   convention and the `tools/<course_short>-synthesis/` naming rule).
5. **`lesson-animator/CHANGELOG.md`** — field notes from the pattern scene's first production
   use (pre-reveal anchoring, collision management, dimmed-layer collision exclusion) and the
   engine wishes list from Lab 03's LESSON_PLANS.md (bench mode filter, named datasets + switch
   key, live `limit` key, coordinate claims, projection-band overlay, edge coordinate tags,
   trace-table overlay, pattern `thumbs`).

Earlier commits from this same run (also recorded here for provenance): `1c7c546` lesson-animator
5.9 new `pattern` scene (engine + storyboard reference + build/check script support + example
`examples/pattern-demo/`, verified 0 errors/0 warnings + headless render + no regression on the
placement scene); `792a0d0` SKILL.md description trim.

## 6. Post-publication engine fix — lesson-animator v5.9.1 (2026-12-21, late)

**Bug**: "the last Pause & Predict question skips to the end / jumps to the next video".

**Root cause** (reproduced with Playwright before fixing — on eda-pattern_matching-module-lab3,
eda-detailed-routing-lesson03 and eda-congestion-module-lab6, non-final Part 1, wrong and right
branches; the same regression gate fails pre-patch on every affected engine generation): the
all-parts player armed its next-part countdown on the engine's `answered` postMessage — sent at the
instant an answer is validated — and the `play` handler deliberately kept that countdown
(`if (armedBy !== "answered") cancel()`). With auto-resume (v5.4+) and adaptive reaction clips (v5.7+)
the main audio stays paused through the reaction, so the fixed 7 s countdown fired `load(cur+1)`
mid-reaction / mid-tail, cutting the remaining video and skipping to the next part. Secondary defect:
the engine's `play()` restarted the part from 0 whenever `au.ended || currentTime >= DUR - 0.05`, so an
automatic resume landing at/after EOF replayed the whole part instead of finishing.

**Repro evidence (pre-fix)**: on a non-final part, validating the last question armed the player's
7 s next-part countdown at the validation instant; the jump fired mid-reaction / mid-tail while the
main audio was still paused (measured on the sister repo eda-detailed-routing-lesson03: jump at
dt=7.2 s with the main audio still paused at 93.78 s of 117.97 s — 24 s of tail cut off).

**Fix applied** (zero TTS — no `.m4a`, timing or storyboard file touched; patched with
`tools/patch_last_question.py`, count-verified and idempotent):
- player `index.html`: `answered` is informational only — the next-part countdown arms **only** on the
  lesson's genuine `ended`; any `play` (including an explicit replay) cancels a pending countdown.
- engine `lesson-engine.js` (auto-resume engines): `play(fromTimer)` — automatic resumes (answer 2.5 s
  timer, reaction-end + 0.6 s beat, 9 s safety) pass `fromTimer=true` and never restart the part or
  skip past EOF (`au.ended && fromTimer` → dismiss the card only); only explicit user replays
  (transport Play / Space / Continue / chapter) restart from 0.
- freeze-flow engines (v5.1/v5.2, manual resume): player-only fix with the same unified guard —
  `answered` never arms (a mid-card timer must never navigate), `play` cancels; the genuine `ended`
  still arms the designed auto-advance and the manual prev/next part buttons remain.

**Files changed in this repo**: docs/{,fr,zh}/lessons/lesson-engine.js + index.html (6 files) (engine flow: auto (v5.9 → v5.9.1)). Zero TTS: all audio,
timings and storyboards are byte-identical (`git diff --stat` shows only the engine/player files).

**Verification evidence**:
- `eda-pattern_matching-module-lab3 EN`: **PASS**
- `eda-pattern_matching-module-lab3 FR`: **PASS**
- `eda-pattern_matching-module-lab3 ZH`: **PASS**
- `eda-pattern_matching-module-lab3 mobile`: **PASS**
- `eda-pattern_matching-module-lab3 subpath`: **PASS**

Gate script: `~/.vibe/skills/auto-lab/scripts/test_last_question.py` (serves the site with HTTP Range
support — plain `http.server` lacks Range, Chromium then reports `seekable=[0,0]` and no seek lands).

**Skill feedback loop (Step 7)**: the fix and the regression gate were folded back into
`~/.vibe/skills/` — lesson-animator v5.9.1 (`engine/player.html`, `engine/lesson-engine.js`,
`scripts/build_lesson.py` VERSION, `SKILL.md`, `CHANGELOG.md`) commit `acf32e79db2e8d88f99ab22e4e63369bb2557393`; auto-lab mandatory
Gate 5 rule + `scripts/test_last_question.py` commit `a5e57d265c1ebfcfd3499cc97e445115284da40d`.


### Mobile-First UI/UX Upgrade (2026-12-22) — Step 7 addendum

UI/HTML/CSS/JS only; zero TTS regeneration. Mobile audit (390x844+844x390, Light+Dark, EN/FR/ZH)
found and fixed: shell horizontal overflow from unwrapped inline `<code>` (Lab3: 88px), cramped
≤640px header, <44px lab touch targets, non-full-bleed canvas, late 860px stack breakpoint.
Fixes shipped as `site_src/page.css` append + `site_src/lab-mobile.css` (injected by `build_site.py`)
+ shell iframe ResizeObserver auto-height in `site_src/index.html.tmpl`.
All verification green (test_site, test_lab_site, check_lesson 0/0, test_last_question PASS×3,
mobile audit 0 overflow). Patterns folded into `~/.vibe/skills/` at commit `551d7ef0961e49d98985356048d66bddca4ffa17`
(`lesson-animator/reference/mobile-ui-reference.css`, `auto-lab/scripts/mobile_audit.py`,
auto-lab SKILL.md §7 + Gate 5 landscape pass, lesson-animator CHANGELOG 5.9.3).

---

## Mobile Video Player Layout Fix (2026-12-22) — lesson-animator v5.10.0

UI/HTML/CSS/JS only. **Zero TTS regeneration** — zero `.m4a` or timing files modified (verified via `git status`).
Rebuilt from cached audio + timings via `build_lesson.py` + `build_player.py` + `build_site.py`.

### Problems fixed (proven at 390x844 on real phone viewports)

1. **Stage too small (~50–76% of viewport width)** — stacked horizontal padding/borders across
   site shell `.lessons-card` → `player.html` `body`/`.pl-wrap` → lesson part `body`/`.wrap`
   (including the v5.4 `html.embedded .wrap { padding: 14px 16px 6px; }` rule) → `.player` card
   (1px border + 14px radius) squeezed the 16:9 stage.
2. **Control bar clipped off the right edge** — the v5.8 ≤640px layout used
   `grid-template-areas: "scrub scrub" "play opts"` with the 44px play button in a left column,
   squeezing `.opts` so the 1.5× speed button, subtitles dropdown and volume slider were cut off.
   Transport height was 283px.
3. **No fullscreen button** — phone users had no way to enlarge the stage.

### Fixes (lesson-animator v5.10.0 engine + repo shell CSS)

| Surface | Fix |
|---|---|
| `engine/lesson.css` | Full-bleed at ≤640px: `body` padding 0, `.wrap` max-width 100%, `.player` border 0 + radius 0. Override `html.embedded .wrap` padding at END of file (specificity: v5.4 rule comes later). |
| `engine/lesson.css` | Compact 2-row control bar: flat grid (`.time` out of `.scrub`, `.seg` out of `.opts`). Mobile areas: `"scrub scrub scrub scrub"` / `"play time seg fs"` / `"opts opts opts opts"`. Hide 1.25×/1.75× speed buttons on phones. Compact sizing: 12.5px font, 6px 10px padding, 38px min-height, `min-width: 0`. |
| `engine/lesson.css` | Captions tightened: 15px font, 8px 10px padding, min-height 2.8em. |
| `engine/lesson-engine.js` | Transport HTML flattened; new `.fsbtn` fullscreen button (Fullscreen API + webkit fallback + `fullscreenchange` sync); new I18N key `fullscreen` (en/fr/zh). |
| `engine/player.html` | At ≤640px when embedded: `body`/`.pl-wrap` padding 0; `.pl-top`/`.pl-parts`/`.pl-bar` get 6px side margin. |
| `site_src/page.css` | Full-bleed lessons section at ≤640px: `#lessons .wrap-wide` padding 4px, `.lessons-card` padding 0 + no side borders. |

### Measured results (390x844 portrait, embedded via site shell)

| Metric | Before | After |
|---|---|---|
| Stage width | ~297px (76% of 390px) | **382px (98% of 390px, 100% of iframe)** |
| Transport height | 283px | **155px** |
| Clipped controls | speed/subtitles/volume cut off | **0 clipped** |
| Player border/radius | 1px / 14px | **0px / 0px** |
| Fullscreen button | none | **⛶ present** |

### Verification (all green)

- `check_lesson.py`: 15/15 part pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `tools/test_site.py`: see per-repo counts in commit message
- `tools/test_lab_site.py`: see per-repo counts in commit message
- `test_last_question.py`: **PASS** × 3 (EN, FR, ZH)
- Upgraded `mobile_audit.py` (inside-iframe assertions): **72 checks, 0 failed** per repo —
  stage ≥85% of viewport, zero clipped controls, fullscreen button present, fresh screenshots

### Step 7 (skill feedback loop)

Folded into `~/.vibe/skills/` at commits `28f2f3f` (v5.10.0 engine) + `b2530b2d69af18141aafbe57bfea5890eb1d5f04` (specificity fix):
- `lesson-animator/engine/lesson.css` + `lesson-engine.js` + `player.html` — v5.10.0 engine
- `lesson-animator/CHANGELOG.md` — 5.10.0 entry
- `auto-lab/scripts/mobile_audit.py` — inside-iframe stage-width + clipped-controls assertions
- `auto-lab/SKILL.md` — Gate 5 mandatory inside-iframe player assertions

---

## Desktop Transport Bar Regression Fix (2026-12-22) — lesson-animator v5.10.1

UI/CSS only. **Zero TTS regeneration** — zero `.m4a` or timing files modified (verified via sha256
before/after snapshots + `git status`: only `docs/{,fr,zh}/lessons/` part pages + players changed).
Rebuilt from cached audio + timings via `build_lesson.py` + `build_player.py`
(15 part pages + 3 players).

### Problem (v5.10.0 regression, observed at ~1280px desktop)

1. **Scrubber crushed to ~30–48px** — the v5.10.0 desktop grid (`auto 1fr auto auto auto`, areas
   `"play scrub seg opts fs"` / `". time . . ."`) let the auto columns (seg 240px + opts ~518px
   max-content) take everything, leaving the `1fr` scrub column ~3% of the player width.
2. **Time readout wrapped vertically into 3 lines** ("0:00" / "/" / "1:47", measured 32×60px) — it
   sat in the crushed column with no `white-space: nowrap`.
3. **"Sounds" wrapped onto a stray second row** under the volume slider (`.opts` `flex-wrap: wrap`
   under grid pressure).

### Fix (lesson-animator v5.10.1, `engine/lesson.css` — additive only)

All new rules live in `@media (min-width: 641px)` blocks appended at the END of the file, so the
≤640px mobile cascade is bit-for-bit unchanged (verified: **0 differing pixels** vs v5.10.0 at
390×844; identical stage/transport metrics).

- Desktop (>640px) is now a **2-row flex layout**: row 1 = full-width `.scrub` (`flex: 0 0 100%`);
  row 2 = single line — [play] + [.time `nowrap`, `flex-shrink: 0`] on the left, `.seg`'s
  `margin-left: auto` pushing [seg] + [.opts `flex-wrap: nowrap`] + [.fsbtn `order: 1` — the DOM has
  fsbtn before opts; the v5.10.0 grid placed it last via grid-area] to the right. Every row-2 item
  is `flex-shrink: 0` (nothing squishes); `.transport` keeps `flex-wrap: wrap` as an anti-clipping
  safety valve (narrow widths wrap controls to extra rows instead of clipping off the right edge).
- Compact sizing fits the ~880px transport content of a 1280px desktop embedded via
  shell→player→part: 12.5px fonts, 5px 6–7px button padding, 50px volume slider, 3px opts gap, 6px
  column gap, 42px play / 36px fullscreen, `.scrub input { margin: 0 }` (Chromium UA gives range
  inputs a 2px margin that overhangs the track).
- Intermediate tier (641–939px part-page width) hides the 1.25×/1.75× pills + subtitles label text
  (the mobile pattern) + smaller volume, so row 2 stays one line at 1024×768 and 844×390 landscape.

### Measured results (1280×800 desktop, embedded via site shell → player → part)

| Metric | Before (v5.10.0) | After (v5.10.1) |
|---|---|---|
| Scrub width | 32px (**3.4%** of player) | **882px (96.3%)** via shell / 914px (96.4%) via player |
| Time readout | 32×60px (3 vertical lines) | **88×19px (single line)** |
| Row-2 controls | multiple rows, "Sounds" wrapped | **5/5 on one row, opts one row, 0 clipped** |
| Mobile 390×844 | stage 100% of iframe, 0 clipped | **unchanged — pixel-identical (0 diff px)** |

### Verification (all green)

- `check_lesson.py`: 15/15 part pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `tools/test_site.py`: **324 checks, 0 failed**
- `tools/test_lab_site.py`: **261 ok, 0 FAIL**
- `test_last_question.py`: **PASS** × 4 (EN, FR `--prefix fr/`, ZH `--prefix zh/`, mobile)
- Upgraded `mobile_audit.py` (with the new mandatory desktop transport gate): **108 checks, 0 failed** —
  desktop 1280×800 (via player AND shell, EN/FR/ZH): scrub ≥70% of player, time ≤28px single line,
  row 2 single row, opts single row, scrub own row, zero clipping + fresh desktop screenshots;
  mobile 390×844 + 844×390 (Light+Dark, EN/FR/ZH): stage ≥85%, zero clipped controls, fsbtn present

### Step 7 (skill feedback loop)

Folded into `~/.vibe/skills/` at commit **`e1a2813d4523bf8da687b23b571fcdcaa4e0b32f`**:
- `lesson-animator/engine/lesson.css` — v5.10.1 desktop 2-row flex transport (+ `VERSION = "5.10.1"` in `build_lesson.py`)
- `lesson-animator/CHANGELOG.md` + `SKILL.md` — 5.10.1 entries
- `auto-lab/scripts/mobile_audit.py` — mandatory desktop transport regression assertions at 1280×800
  (validated: the gate FAILS on v5.10.0 builds — scrub 3.4%, time 60px, opts wrapped — and passes on v5.10.1)
- `auto-lab/SKILL.md` — Gate 5 documents the mandatory desktop transport regression gate

---

## Hybrid Adaptive Mobile Video (2026-12-22) — lesson-animator v5.11.0

UI/HTML/CSS/JS only. **Zero TTS regeneration** — zero `.m4a` or timing files modified (verified via sha256
before/after snapshots: 76 media files checksummed, 0 changed). Rebuilt from cached audio + timings via
`build_lesson.py` + `build_player.py` (15 part pages + 3 players) + `build_site.py` (shell regenerated from
the patched sources: `build_site.py` iframe allow chain, `site_src/index.html.tmpl` sizeFrame guards +
pseudo-fs listener, `site_src/page.css` v5.11.0 block — applied idempotently by
`tools/patch_shell_v5110.py`). `tools/test_site.py`'s iframe-allow assertion updated to the new
`allow="autoplay; fullscreen; screen-wake-lock"` contract.

### What shipped

1. **Smart fullscreen** (`engine/lesson-engine.js`): `.fsbtn` tries native `requestFullscreen()`
   synchronously inside the tap handler, then `screen.orientation.lock("landscape")` on resolve
   (`unlock()` on exit). Both chain iframes carry `allowfullscreen` +
   `allow="autoplay; fullscreen; screen-wake-lock"` (player `.pl-frame`, shell `.lesson-player`).
2. **iOS pseudo-fullscreen fallback**: when native is unavailable/rejects (iPhone Safari), a CSS
   pseudo-fullscreen activates and posts `{type:"lesson-pseudo-fs"}` up part → player → shell; the
   top-level iframe expands to `position:fixed; inset:0; 100vw/100dvh; z-index:9999` with body scroll
   locked, plus a compact dismissible localized "Rotate phone for widescreen" hint (EN/FR/ZH) in
   portrait. Second tap restores every level cleanly.
3. **Screen Wake Lock** while playing (released on pause/ended/visibilitychange, silently skipped
   when unsupported/denied).
4. **Automatic landscape theater mode** at `(orientation:landscape) and (max-height:500px)`: shell
   chrome collapses (title card folded, player iframe viewport-locked via CSS `!important`), player
   chrome compacts (single-line title, one-row part list, nav folded, `.pl-frame` viewport-locked),
   part page folds its header and sizes the stage from the available HEIGHT with the exact 16:9 box
   preserved (`width: min(100%, (100dvh - chrome) * 16/9)`, centered) — zero overflow, zero clipping.

### Measured results (upgraded `viewport_audit.py` — gates validated to FAIL on the pre-v5.11.0 build first)

| Metric | Before (v5.10.1) | After (v5.11.0) |
|---|---|---|
| Landscape 844×390 part iframe viewport (via player) | 1250px content-sized (stage overflowed screen) | **314px viewport-locked** |
| Landscape 844×390 stage (via player / via shell) | 770×433 / 712×401 (overflowing) | **348×196 / 338×190 (16:9, fits)** |
| Landscape transport | below the fold | **visible, 0 clipped, captions non-overlapping** |
| Pseudo-fullscreen (stubbed reject) | none | **part→player→shell activate + restore, EN/FR/ZH** |
| Portrait 390×844 stage | 100% of iframe | **unchanged — 100%, 0 clipped** |
| Desktop 1280×800 scrub | 96.3–96.4% | **unchanged — 96.3–96.4%, time single line** |

### Verification (all green)

- `check_lesson.py`: 15/15 part pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `tools/test_site.py`: **324 checks, 0 failed**
- `tools/test_lab_site.py`: **261 ok, 0 FAIL**
- `test_last_question_parallel.py`: **4/4 PASS** (EN/FR/ZH/mobile concurrent)
- Upgraded `viewport_audit.py` (with the mandatory v5.11.0 gates): **189 checks, 0 failed** — iframe allow chain,
  844×390 landscape theater (via player AND shell), pseudo-fs full-chain fallback + restore,
  portrait + desktop regression passes, fresh screenshots visually inspected

### Step 7 (skill feedback loop)

Folded into `~/.vibe/skills/` at commit **`474e463f09dc2d521df5e6123a7a6b2f16d1fa5f`**:
- `lesson-animator/engine/lesson-engine.js` — hybrid fsbtn handler (native + orientation lock + pseudo-fs
  fallback + rotate hint) + Screen Wake Lock; `engine/player.html` — allow chain + pseudo-fs relay +
  theater CSS; `engine/lesson.css` — pseudo-fs + theater blocks (additive, appended at end of file);
  `VERSION = "5.11.0"`; CHANGELOG + SKILL.md entries with measured metrics
- `auto-lab/scripts/viewport_audit.py` — mandatory v5.11.0 gates (allow chain, landscape theater,
  pseudo-fs fallback), validated to FAIL on pre-v5.11.0 builds (24/24 new assertions failed on v5.10.1)
- `auto-lab/SKILL.md` — Gate 5 documents the new mandatory gates
