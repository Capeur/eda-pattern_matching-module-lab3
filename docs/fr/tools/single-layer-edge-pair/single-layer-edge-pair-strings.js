/**
 * single-layer-edge-pair-strings.js — ALL user-facing text of the Lab 03 "Single-layer
 * edge-pair (space)" lab. Pure data (no DOM, no logic): single-layer-edge-pair.js composes
 * the UI from these templates and fills the {placeholders} with numbers taken from
 * single-layer-edge-pair-lab-model.js, so every number on screen comes from running code,
 * never from a string. tests read this file too (node dump) to click the exact button labels
 * and to check that "en" and "fr" have the SAME SHAPE (same keys, recursively).
 *
 * Curriculum-map standing gates (CURRICULUM_MAP.md, Lab 03 row):
 *  (a) the lab OPENS with the Lab 02 intro bridge (introBridge, first line of starterNote);
 *  (b) zero overlap — Lab 02's edge extraction is referenced in one sentence, never re-taught;
 *  (c) the lab CLOSES with the Lab 04 handoff hook (handoffHook, last line of starterNote);
 *  (d) N+1 ban — no Lab 04+ concept words anywhere except inside the mandated handoffHook.
 */

export const DEFAULT_LANG = "fr";

export const STRINGS = {
  en: {
    starterButton: "Reset workspace",
    idlePrompt:
      "Pick a challenge and click <strong>Start</strong>. Pick two shapes on the chip (or use their buttons), read the gap, record the markers — then <strong>Check</strong>. Nothing passes until you do it yourself: on load, on Start, from a preset or from the study reveal, no challenge passes.",
    introBridge:
      "Lab 02 gave you every edge of every shape. Now we compare the facing edges of two shapes on the same layer.",
    handoffHook:
      "Space rules compare two shapes. But a single shape can break a rule all by itself. How thin is too thin? Lab 04 measures each region's smallest extent.",
    starterNote:
      "<p><strong>Your job:</strong> {bridge}</p><p>On this chip ({chipW}×{chipH}, shapes {shapeList}) the space rule for layer {layer} is min_space = {limit}. Pick two shapes: the measurer shows the gap between their facing edges and a verdict. When the gap is under the limit, record the marker — the challenges check <em>your</em> recorded markers, never a button that runs the match for you.</p><p>{hook}</p>",
    buttons: {
      record: "Record marker",
      clear: "Clear recorded markers",
      reset: "Reset to starter",
      reveal: "Reveal golden (study)",
    },
    view: {
      yours: "view: your measurements and markers",
      revealed: "view: golden revealed (study) — Reset to starter to clear",
      dirty: "view: study view was used — Reset to starter to clear",
    },
    metrics: {
      instance: "instance: {name} · chip {chipW}×{chipH} · rule layer {layer} · min_space {limit}",
      picks: "picked: {picks} — pick one more shape",
      picksNone: "picked: (none — click two shapes)",
      measurement: {
        none: "measurer: (no pair yet)",
        violation: "measurer: {a}–{b} · gap {gap} < limit {limit} — VIOLATION (record it)",
        pass: "measurer: {a}–{b} · gap {gap} ≥ limit {limit} — pass (no marker)",
        notNeighbors: "measurer: {a}–{b} · y-projections do not strictly overlap — not neighbors, no gap",
        offLayer: "measurer: {a}–{b} · not both on layer {layer} — never paired",
        noRule: "measurer: layer {layer} has no min_space rule — skipped",
      },
      markers: "recorded markers: {n} — {list}",
      markersNone: "recorded markers: 0",
      goldenLine: "golden for this instance (study only — never counts): {list}",
      view: "{view}",
      acted: "your actions since Start: {acted}",
      actedYes: "yes",
      actedNo: "none yet",
      tip: "tip: click two shapes on the chip or use the shape buttons · Record marker keeps a violating pair · challenges check only your own work",
    },
    widgets: {
      limit: {
        title: "min_space trade-off — drag the {layer} limit",
        slider: "limit",
        value: "min_space = {slider}",
        quick: "back to {rule}",
        ruleLine: "rule limit {rule}: {count} marker(s)",
        sliderLine: "slider limit {slider}: {count} marker(s) — {list}",
        listNone: "none",
        badgeSame: "live badge: no pair flips between {rule} and {slider} — same verdicts",
        badgeFlip: "live badge: {flips}",
        flipToPass: "{pair} (gap {gap}): violation at {rule} → pass at {slider}",
        flipToViolation: "{pair} (gap {gap}): pass at {rule} → violation at {slider}",
      },
      trace: {
        title: "Pair trace table — every candidate pair on {layer}",
        pair: "pair",
        overlap: "strict y-overlap?",
        gap: "gap",
        limit: "limit",
        verdict: "verdict",
        yes: "yes",
        no: "no",
        gapNone: "—",
        verdicts: {
          violation: "VIOLATION",
          pass: "pass",
          "not-neighbors": "not neighbors",
          "no-rule": "no rule",
        },
      },
      replay: {
        title: "Match replay — one pair at a time",
        prev: "← Prev",
        next: "Next →",
        play: "Replay",
        step0: "step 0/{n}: no pair processed yet — markers so far: 0",
        step: "step {k}/{n}: pair {a}–{b} — {what} — markers so far: {m}",
        whatViolation: "gap {gap} < {limit} → marker",
        whatPass: "gap {gap} ≥ {limit} → pass",
        whatNotNeighbors: "no strict y-overlap → not neighbors",
      },
      rules: {
        title: "Rule checklist — the pair under the measurer",
        idle: "pick two shapes to run the checklist",
        badges: { LAYER: "LAYER", Y_OVERLAP: "Y-OVERLAP", GAP: "GAP", LIMIT: "LIMIT" },
        titles: {
          LAYER: "both shapes on layer {layer}",
          Y_OVERLAP: "strict y-projection overlap",
          GAP: "facing-edge gap measured",
          LIMIT: "gap {gap} < limit {limit}",
        },
        ok: "holds",
        bad: "fails",
      },
      zone: {
        bandTag: "keep-out {limit}",
        excludedTag: "not on {layer}",
      },
    },
    instances: {
      canonical: "canonical chip (from Lab 02)",
      ytouch: "y-touching trap",
      touching: "x-touching trap",
      equal: "equality trap",
      limitflip: "limit 4 variant",
      multi: "three in a row",
      cross: "cross-layer trap",
    },
    challenges: {
      "measure-ab": {
        title: "Measure A and B",
        prompt:
          "Pick shapes A and B (click them on the chip or use the buttons). The measurer must show gap 1 under limit 2 — a violation.",
        hint: "Click A, then B. A ends at x=10, B starts at x=11: the gap is 11 − 10 = 1.",
      },
      "measure-bd-pass": {
        title: "Measure B and D — a pass",
        prompt:
          "Pick B and D. The measurer must show gap 3, which is NOT under limit 2 — a pass, no marker.",
        hint: "B ends at x=15, D starts at x=18: gap 3. 3 ≥ 2, so the pair passes.",
      },
      "record-ab": {
        title: "Record the A–B marker",
        prompt:
          "Measure A and B, then click Record marker. Your recorded list must hold exactly one marker: A–B, value 1, limit 2.",
        hint: "Pick A, pick B, then Record marker. Recording a passing pair does nothing.",
      },
      "golden-all-pairs": {
        title: "Measure all three pairs",
        prompt:
          "Measure all three M1 pairs — A–B, A–D, B–D — and record only the violation. Your list must equal the golden: one marker, A–B value 1 limit 2.",
        hint: "A–D gap 8 and B–D gap 3 both pass; only A–B violates.",
      },
      "ytouch-not-neighbor": {
        title: "Y-touching is not a neighbor",
        prompt:
          "This instance's two shapes touch only in y. Pick P and Q: the measurer must say not neighbors (no gap). Record nothing.",
        hint: "Q starts at y=5 exactly where P ends — touching heights do not count as overlap.",
      },
      "touching-violates": {
        title: "Touching violates",
        prompt:
          "Here the two shapes touch in x. Pick P and Q: gap 0, and 0 < 2 — a violation. Record the marker (value 0, limit 2).",
        hint: "P ends at x=5 and Q starts at x=5: the gap is 0, and 0 is under the limit.",
      },
      "equal-limit-passes": {
        title: "Equality passes",
        prompt:
          "Pick E and F: gap 2 equals the limit 2. Equality PASSES — the measurer says pass. Record nothing.",
        hint: "E ends at x=4, F starts at x=6: gap 2. The comparison is strict: 2 < 2 is false.",
      },
      "limit-flip": {
        title: "The limit flips verdicts",
        prompt:
          "On this instance the M1 limit is 4. Measure all three pairs and record every violation: A–B (gap 1) and B–D (gap 3) both break; A–D (gap 8) passes. Record in the matcher's order: A–B first, then B–D.",
        hint: "With limit 4, gaps 1 and 3 are both under it; gap 8 is not.",
      },
      "multi-pair-order": {
        title: "Marker order follows the shape list",
        prompt:
          "Record both markers in the matcher's order — the pair that comes first in the shape list first: S1–S2, then S2–S3. Both have gap 1, limit 2.",
        hint: "Measure S1 and S2, record; then measure S2 and S3, record. Recording S2–S3 first fails the order check.",
      },
      "cross-layer-never": {
        title: "Cross-layer pairs never form",
        prompt:
          "A is on M1, C is on M2 — and they overlap. Pick A and C: the measurer must refuse (not both on M1). Record nothing.",
        hint: "The layer filter runs first: only same-layer pairs are ever measured.",
      },
    },
  },

  fr: {
    starterButton: "Réinitialiser l'espace",
    idlePrompt:
      "Choisissez un défi et cliquez sur <strong>Commencer</strong>. Sélectionnez deux formes sur la puce (ou utilisez leurs boutons), lisez l'écart, enregistrez les marqueurs — puis <strong>Vérifier</strong>. Rien ne passe tant que vous ne l'avez pas fait vous-même : au chargement, au démarrage, depuis un préréglage ou depuis la révélation d'étude, aucun défi ne passe.",
    introBridge:
      "Le Lab 02 vous a donné chaque bord de chaque forme. Maintenant nous comparons les bords face à face de deux formes sur la même couche.",
    handoffHook:
      "Les règles d'espace comparent deux formes. Mais une seule forme peut enfreindre une règle à elle seule. Quand est-ce trop mince ? Le Lab 04 mesure la plus petite étendue de chaque région.",
    starterNote:
      "<p><strong>Votre mission :</strong> {bridge}</p><p>Sur cette puce ({chipW}×{chipH}, formes {shapeList}) la règle d'espace de la couche {layer} est min_space = {limit}. Sélectionnez deux formes : le mesureur affiche l'écart entre leurs bords face à face et un verdict. Quand l'écart est sous la limite, enregistrez le marqueur — les défis vérifient <em>vos</em> marqueurs enregistrés, jamais un bouton qui exécute la correspondance à votre place.</p><p>{hook}</p>",
    buttons: {
      record: "Enregistrer le marqueur",
      clear: "Effacer les marqueurs",
      reset: "Revenir au départ",
      reveal: "Révéler la référence (étude)",
    },
    view: {
      yours: "vue : vos mesures et vos marqueurs",
      revealed: "vue : référence révélée (étude) — Revenir au départ pour effacer",
      dirty: "vue : la vue d'étude a été utilisée — Revenir au départ pour effacer",
    },
    metrics: {
      instance: "instance : {name} · puce {chipW}×{chipH} · couche de règle {layer} · min_space {limit}",
      picks: "sélection : {picks} — sélectionnez encore une forme",
      picksNone: "sélection : (aucune — cliquez deux formes)",
      measurement: {
        none: "mesureur : (aucune paire pour l'instant)",
        violation: "mesureur : {a}–{b} · écart {gap} < limite {limit} — VIOLATION (enregistrez-la)",
        pass: "mesureur : {a}–{b} · écart {gap} ≥ limite {limit} — conforme (pas de marqueur)",
        notNeighbors: "mesureur : {a}–{b} · les projections en y ne se chevauchent pas strictement — pas voisins, pas d'écart",
        offLayer: "mesureur : {a}–{b} · pas toutes deux sur la couche {layer} — jamais appariées",
        noRule: "mesureur : la couche {layer} n'a pas de règle min_space — ignorée",
      },
      markers: "marqueurs enregistrés : {n} — {list}",
      markersNone: "marqueurs enregistrés : 0",
      goldenLine: "référence de cette instance (étude seulement — ne compte jamais) : {list}",
      view: "{view}",
      acted: "vos actions depuis Commencer : {acted}",
      actedYes: "oui",
      actedNo: "aucune pour l'instant",
      tip: "astuce : cliquez deux formes sur la puce ou utilisez les boutons de formes · Enregistrer garde une paire en violation · les défis ne vérifient que votre propre travail",
    },
    widgets: {
      limit: {
        title: "Compromis min_space — faites glisser la limite {layer}",
        slider: "limite",
        value: "min_space = {slider}",
        quick: "retour à {rule}",
        ruleLine: "limite de la règle {rule} : {count} marqueur(s)",
        sliderLine: "limite du curseur {slider} : {count} marqueur(s) — {list}",
        listNone: "aucun",
        badgeSame: "badge en direct : aucune paire ne bascule entre {rule} et {slider} — mêmes verdicts",
        badgeFlip: "badge en direct : {flips}",
        flipToPass: "{pair} (écart {gap}) : violation à {rule} → conforme à {slider}",
        flipToViolation: "{pair} (écart {gap}) : conforme à {rule} → violation à {slider}",
      },
      trace: {
        title: "Table de trace des paires — chaque paire candidate sur {layer}",
        pair: "paire",
        overlap: "chevauchement strict en y ?",
        gap: "écart",
        limit: "limite",
        verdict: "verdict",
        yes: "oui",
        no: "non",
        gapNone: "—",
        verdicts: {
          violation: "VIOLATION",
          pass: "conforme",
          "not-neighbors": "pas voisins",
          "no-rule": "pas de règle",
        },
      },
      replay: {
        title: "Relecture de la correspondance — une paire à la fois",
        prev: "← Préc.",
        next: "Suiv. →",
        play: "Rejouer",
        step0: "étape 0/{n} : aucune paire traitée — marqueurs jusqu'ici : 0",
        step: "étape {k}/{n} : paire {a}–{b} — {what} — marqueurs jusqu'ici : {m}",
        whatViolation: "écart {gap} < {limit} → marqueur",
        whatPass: "écart {gap} ≥ {limit} → conforme",
        whatNotNeighbors: "pas de chevauchement strict en y → pas voisins",
      },
      rules: {
        title: "Liste de contrôle des règles — la paire sous le mesureur",
        idle: "sélectionnez deux formes pour lancer la liste de contrôle",
        badges: { LAYER: "COUCHE", Y_OVERLAP: "CHEVAUCHEMENT-Y", GAP: "ÉCART", LIMIT: "LIMITE" },
        titles: {
          LAYER: "les deux formes sur la couche {layer}",
          Y_OVERLAP: "chevauchement strict des projections en y",
          GAP: "écart entre bords face à face mesuré",
          LIMIT: "écart {gap} < limite {limit}",
        },
        ok: "tient",
        bad: "échoue",
      },
      zone: {
        bandTag: "zone d'exclusion {limit}",
        excludedTag: "pas sur {layer}",
      },
    },
    instances: {
      canonical: "puce canonique (du Lab 02)",
      ytouch: "piège du contact en y",
      touching: "piège du contact en x",
      equal: "piège de l'égalité",
      limitflip: "variante limite 4",
      multi: "trois à la file",
      cross: "piège inter-couches",
    },
    challenges: {
      "measure-ab": {
        title: "Mesurer A et B",
        prompt:
          "Sélectionnez les formes A et B (cliquez-les sur la puce ou utilisez les boutons). Le mesureur doit afficher un écart de 1 sous la limite 2 — une violation.",
        hint: "Cliquez A, puis B. A finit à x=10, B commence à x=11 : l'écart vaut 11 − 10 = 1.",
      },
      "measure-bd-pass": {
        title: "Mesurer B et D — un conforme",
        prompt:
          "Sélectionnez B et D. Le mesureur doit afficher un écart de 3, qui n'est PAS sous la limite 2 — conforme, pas de marqueur.",
        hint: "B finit à x=15, D commence à x=18 : écart 3. 3 ≥ 2, donc la paire est conforme.",
      },
      "record-ab": {
        title: "Enregistrer le marqueur A–B",
        prompt:
          "Mesurez A et B, puis cliquez sur Enregistrer le marqueur. Votre liste doit contenir exactement un marqueur : A–B, valeur 1, limite 2.",
        hint: "Sélectionnez A, sélectionnez B, puis Enregistrer. Enregistrer une paire conforme ne fait rien.",
      },
      "golden-all-pairs": {
        title: "Mesurer les trois paires",
        prompt:
          "Mesurez les trois paires M1 — A–B, A–D, B–D — et n'enregistrez que la violation. Votre liste doit égaler la référence : un marqueur, A–B valeur 1 limite 2.",
        hint: "A–D écart 8 et B–D écart 3 sont toutes deux conformes ; seule A–B viole.",
      },
      "ytouch-not-neighbor": {
        title: "Le contact en y n'est pas un voisinage",
        prompt:
          "Les deux formes de cette instance ne se touchent qu'en y. Sélectionnez P et Q : le mesureur doit dire pas voisins (pas d'écart). N'enregistrez rien.",
        hint: "Q commence à y=5 exactement là où P finit — des hauteurs qui se touchent ne comptent pas comme chevauchement.",
      },
      "touching-violates": {
        title: "Le contact viole",
        prompt:
          "Ici les deux formes se touchent en x. Sélectionnez P et Q : écart 0, et 0 < 2 — une violation. Enregistrez le marqueur (valeur 0, limite 2).",
        hint: "P finit à x=5 et Q commence à x=5 : l'écart vaut 0, et 0 est sous la limite.",
      },
      "equal-limit-passes": {
        title: "L'égalité passe",
        prompt:
          "Sélectionnez E et F : écart 2 égal à la limite 2. L'égalité PASSE — le mesureur dit conforme. N'enregistrez rien.",
        hint: "E finit à x=4, F commence à x=6 : écart 2. La comparaison est stricte : 2 < 2 est faux.",
      },
      "limit-flip": {
        title: "La limite fait basculer les verdicts",
        prompt:
          "Sur cette instance la limite M1 est 4. Mesurez les trois paires et enregistrez chaque violation : A–B (écart 1) et B–D (écart 3) cassent toutes deux ; A–D (écart 8) passe. Enregistrez dans l'ordre du matcher : A–B d'abord, puis B–D.",
        hint: "Avec la limite 4, les écarts 1 et 3 sont tous deux dessous ; l'écart 8 ne l'est pas.",
      },
      "multi-pair-order": {
        title: "L'ordre des marqueurs suit la liste des formes",
        prompt:
          "Enregistrez les deux marqueurs dans l'ordre du matcher — la paire qui vient en premier dans la liste des formes d'abord : S1–S2, puis S2–S3. Les deux ont écart 1, limite 2.",
        hint: "Mesurez S1 et S2, enregistrez ; puis mesurez S2 et S3, enregistrez. Enregistrer S2–S3 d'abord fait échouer le contrôle d'ordre.",
      },
      "cross-layer-never": {
        title: "Les paires inter-couches ne se forment jamais",
        prompt:
          "A est sur M1, C est sur M2 — et elles se chevauchent. Sélectionnez A et C : le mesureur doit refuser (pas toutes deux sur M1). N'enregistrez rien.",
        hint: "Le filtre de couche s'applique d'abord : seules les paires de même couche sont mesurées.",
      },
    },
  },
  zh: {
  "starterButton": "重置工作区",
  "idlePrompt": "选择一个挑战并点击 <strong>开始</strong>。在芯片上选择两个图形（或使用它们的按钮），读出间距，记录标记——然后 <strong>检查</strong>。在你自己操作之前没有挑战会通过：加载时、点击开始、从预设或从学习揭示都不会通过。",
  "introBridge": "实验 02 给了你每个图形的每条边。现在我们比较同一层上两个图形相对的边。",
  "handoffHook": "间距规则比较两个图形。但一个图形也能自己违反规则。多薄才算太薄？实验 04 测量每个区域的最小跨度。",
  "starterNote": "<p><strong>你的任务：</strong> {bridge}</p><p>在这块芯片（{chipW}×{chipH}，图形 {shapeList}）上，层 {layer} 的间距规则是 min_space = {limit}。选择两个图形：测量器显示它们相对边之间的间距和判定。当间距低于限制时，记录标记——挑战检查 <em>你</em> 记录的标记，从不检查一个替你运行匹配的按钮。</p><p>{hook}</p>",
  "buttons": {
    "record": "记录标记",
    "clear": "清除已记录的标记",
    "reset": "重置为初始状态",
    "reveal": "揭示基准（学习）"
  },
  "view": {
    "yours": "视图：你的测量和标记",
    "revealed": "视图：基准已揭示（学习）——重置为初始状态以清除",
    "dirty": "视图：已使用学习视图——重置为初始状态以清除"
  },
  "metrics": {
    "instance": "实例：{name} · 芯片 {chipW}×{chipH} · 规则层 {layer} · min_space {limit}",
    "picks": "已选：{picks}——再选一个图形",
    "picksNone": "已选：（无——点击两个图形）",
    "measurement": {
      "none": "测量器：（还没有对）",
      "violation": "测量器：{a}–{b} · 间距 {gap} < 限制 {limit}——违规（记录它）",
      "pass": "测量器：{a}–{b} · 间距 {gap} ≥ 限制 {limit}——通过（无标记）",
      "notNeighbors": "测量器：{a}–{b} · y 投影没有严格重叠——不是邻居，没有间距",
      "offLayer": "测量器：{a}–{b} · 并非都在层 {layer} 上——永不配对",
      "noRule": "测量器：层 {layer} 没有 min_space 规则——跳过"
    },
    "markers": "已记录的标记：{n}——{list}",
    "markersNone": "已记录的标记：0",
    "goldenLine": "此实例的基准（仅学习——从不计数）：{list}",
    "view": "{view}",
    "acted": "自开始以来你的操作：{acted}",
    "actedYes": "有",
    "actedNo": "还没有",
    "tip": "提示：在芯片上点击两个图形或使用图形按钮 · 记录标记会保留违规对 · 挑战只检查你自己的工作"
  },
  "widgets": {
    "limit": {
      "title": "min_space 权衡——拖动 {layer} 的限制",
      "slider": "限制",
      "value": "min_space = {slider}",
      "quick": "回到 {rule}",
      "ruleLine": "规则限制 {rule}：{count} 个标记",
      "sliderLine": "滑块限制 {slider}：{count} 个标记——{list}",
      "listNone": "无",
      "badgeSame": "实时徽章：{rule} 与 {slider} 之间没有对翻转——判定相同",
      "badgeFlip": "实时徽章：{flips}",
      "flipToPass": "{pair}（间距 {gap}）：在 {rule} 时违规 → 在 {slider} 时通过",
      "flipToViolation": "{pair}（间距 {gap}）：在 {rule} 时通过 → 在 {slider} 时违规"
    },
    "trace": {
      "title": "成对追踪表——{layer} 上每个候选对",
      "pair": "对",
      "overlap": "严格 y 重叠？",
      "gap": "间距",
      "limit": "限制",
      "verdict": "判定",
      "yes": "是",
      "no": "否",
      "gapNone": "—",
      "verdicts": {
        "violation": "违规",
        "pass": "通过",
        "not-neighbors": "不是邻居",
        "no-rule": "无规则"
      }
    },
    "replay": {
      "title": "匹配回放——逐对进行",
      "prev": "← 上一个",
      "next": "下一个 →",
      "play": "回放",
      "step0": "第 0/{n} 步：还没有处理对——目前标记：0",
      "step": "第 {k}/{n} 步：对 {a}–{b}——{what}——目前标记：{m}",
      "whatViolation": "间距 {gap} < {limit} → 标记",
      "whatPass": "间距 {gap} ≥ {limit} → 通过",
      "whatNotNeighbors": "没有严格 y 重叠 → 不是邻居"
    },
    "rules": {
      "title": "规则检查列表——测量器下的对",
      "idle": "选择两个图形运行检查列表",
      "badges": {
        "LAYER": "层",
        "Y_OVERLAP": "Y-重叠",
        "GAP": "间距",
        "LIMIT": "限制"
      },
      "titles": {
        "LAYER": "两个图形都在层 {layer} 上",
        "Y_OVERLAP": "y 投影严格重叠",
        "GAP": "已测量相对边之间的间距",
        "LIMIT": "间距 {gap} < 限制 {limit}"
      },
      "ok": "成立",
      "bad": "不成立"
    },
    "zone": {
      "bandTag": "排除 {limit}",
      "excludedTag": "不在 {layer} 上"
    }
  },
  "instances": {
    "canonical": "标准芯片（来自实验 02）",
    "ytouch": "y 相接陷阱",
    "touching": "x 相接陷阱",
    "equal": "相等陷阱",
    "limitflip": "限制 4 变体",
    "multi": "排成一行的三个",
    "cross": "跨层陷阱"
  },
  "challenges": {
    "measure-ab": {
      "title": "测量 A 和 B",
      "prompt": "选择图形 A 和 B（在芯片上点击它们或使用按钮）。测量器必须显示间距 1 低于限制 2——违规。",
      "hint": "点击 A，然后点击 B。A 结束于 x=10，B 开始于 x=11：间距是 11 − 10 = 1。"
    },
    "measure-bd-pass": {
      "title": "测量 B 和 D——通过",
      "prompt": "选择 B 和 D。测量器必须显示间距 3，它不低于限制 2——通过，无标记。",
      "hint": "B 结束于 x=15，D 开始于 x=18：间距 3。3 ≥ 2，所以这一对通过。"
    },
    "record-ab": {
      "title": "记录 A–B 标记",
      "prompt": "测量 A 和 B，然后点击记录标记。你的列表必须恰好包含一个标记：A–B，值 1，限制 2。",
      "hint": "选择 A，选择 B，然后记录标记。记录一个通过的对不会有任何作用。"
    },
    "golden-all-pairs": {
      "title": "测量全部三对",
      "prompt": "测量全部三个 M1 对——A–B、A–D、B–D——只记录违规的那一对。你的列表必须等于基准：一个标记，A–B 值 1 限制 2。",
      "hint": "A–D 间距 8 和 B–D 间距 3 都通过；只有 A–B 违规。"
    },
    "ytouch-not-neighbor": {
      "title": "y 相接不是邻居",
      "prompt": "此实例的两个图形只在 y 方向相接。选择 P 和 Q：测量器必须说不是邻居（没有间距）。不要记录。",
      "hint": "Q 开始于 y=5，恰好是 P 结束的地方——相接的高度不算重叠。"
    },
    "touching-violates": {
      "title": "相接违反",
      "prompt": "这里两个图形在 x 方向相接。选择 P 和 Q：间距 0，且 0 < 2——违规。记录标记（值 0，限制 2）。",
      "hint": "P 结束于 x=5，Q 开始于 x=5：间距是 0，而 0 低于限制。"
    },
    "equal-limit-passes": {
      "title": "相等通过",
      "prompt": "选择 E 和 F：间距 2 等于限制 2。相等通过——测量器说通过。不要记录。",
      "hint": "E 结束于 x=4，F 开始于 x=6：间距 2。比较是严格的：2 < 2 为假。"
    },
    "limit-flip": {
      "title": "限制翻转判定",
      "prompt": "在此实例上 M1 的限制是 4。测量全部三对并记录每一处违规：A–B（间距 1）和 B–D（间距 3）都违规；A–D（间距 8）通过。按匹配器的顺序记录：先 A–B，然后 B–D。",
      "hint": "限制为 4 时，间距 1 和 3 都低于它；间距 8 不低于。"
    },
    "multi-pair-order": {
      "title": "标记顺序跟随图形列表",
      "prompt": "按匹配器的顺序记录两个标记——图形列表中先出现的对先记录：S1–S2，然后 S2–S3。两者都是间距 1，限制 2。",
      "hint": "测量 S1 和 S2，记录；然后测量 S2 和 S3，记录。先记录 S2–S3 会使顺序检查失败。"
    },
    "cross-layer-never": {
      "title": "跨层对永远不组成",
      "prompt": "A 在 M1，C 在 M2——而且它们重叠。选择 A 和 C：测量器必须拒绝（并非都在 M1 上）。不要记录。",
      "hint": "层过滤先执行：只有同层的对才会被测量。"
    }
  }
},
};
