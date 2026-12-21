/**
 * single-layer-edge-pair-lab-model.js — PURE MODEL for the Lab 03 "Single-layer edge-pair
 * (space)" browser lab. No DOM and no UI text: importable from Node
 * (tests/test_model_vs_checker.py drives it with node) and from the UI
 * (single-layer-edge-pair.js), which takes all labels from
 * single-layer-edge-pair-strings.js.
 *
 * The rules implemented here are the canonical PYTHON rules of the module checker
 * courses/learn_pattern_matching/module01-03-single-layer-edge-pair/examples/single_layer_edge_pair_check.py
 * (docstring rules 1-8, printed by --show):
 *   1. Layer filter first: only shapes with shape.layer == layer are paired; cross-layer
 *      pairs never form. A layer with no min_space rule yields [] (the layer is skipped).
 *   2. Pairs are iterated in input order (i < j) over the layer's shapes in input order.
 *   3. A pair is a candidate only when the y-projections overlap STRICTLY:
 *      a.y0 < b.y1 && b.y0 < a.y1. Y-touching (b.y0 == a.y1) is NOT overlap.
 *      (The course helper is named projects_overlap_x but tests Y intervals; the semantics
 *      above are what both twins implement — this file replicates the SEMANTICS.)
 *   4. horizGap: null when the y-projections miss; b.x0 - a.x1 when a is left of b
 *      (a.x1 <= b.x0); the mirror when b is left of a; 0 when x-touching or x-overlapping.
 *      Touching therefore VIOLATES whenever min_space > 0 (0 < limit).
 *   5. A marker is produced only when gap < min_space[layer] (STRICT: gap == limit passes).
 *   6. Marker shapes are ordered [left, right] by x0 (tie: input order).
 *   7. Marker schema {type:"space", layer, shapes:[left,right], value:gap, limit}; the marker
 *      list follows input pair order (i < j).
 *   8. Coordinates are integers (the checker's float policy rejects non-integer input).
 *
 * The shipped platform/assets/pattern-matching-core.js agrees with these rules on every
 * integer probe (Gate 0: 0 DELTA) but hardcodes its instance and cannot inject rules; the
 * upgrade rules forbid editing platform/assets/, so the canonical rules are re-implemented
 * in this tool folder with the instance data mirrored from the module's examples/*.json
 * (tests diff every constant against the JSON files and against the shared core's
 * STARTER/CHIP). This IS the canonical JS core of the Stage 4 rebuild (UPGRADE_NOTES.md
 * Stage 4): tests/test_model_vs_checker.py proves this model equals the checker on every
 * table, probe, limit scan and trace, and that the challenge checks never pass on a fresh
 * state, a preset, or the study reveal.
 *
 * N+1 ban (CURRICULUM_MAP, Lab 03 row): this file contains ONLY the space rule (min_space)
 * and the same-layer filter — nothing owned by a later lab appears here.
 */

// ---------------- instance data (mirrored from the module's examples/*.json) ----------------

function S(id, layer, x0, y0, x1, y1) {
  return { id, layer, x0, y0, x1, y1 };
}

export const INSTANCES = {
  // examples/tiny_patterns.json (the canonical Lab 02 instance; rules scoped to min_space)
  canonical: {
    chip: { x0: 0, y0: 0, x1: 24, y1: 16 },
    layer: "M1",
    shapes: [
      S("A", "M1", 2, 2, 10, 6),
      S("B", "M1", 11, 2, 15, 5),
      S("D", "M1", 18, 2, 19, 8),
      S("C", "M2", 4, 8, 14, 12),
      S("V", "VIA", 5, 3, 7, 5),
    ],
    minSpace: { M1: 2, M2: 2 },
  },
  // examples/ex_ytouch.json — y-touching is NOT a neighbor (strict overlap)
  ytouch: {
    chip: { x0: 0, y0: 0, x1: 12, y1: 10 },
    layer: "M1",
    shapes: [S("P", "M1", 0, 0, 5, 5), S("Q", "M1", 6, 5, 9, 9)],
    minSpace: { M1: 2 },
  },
  // examples/ex_touching.json — x-touching gives gap 0 and VIOLATES (0 < 2)
  touching: {
    chip: { x0: 0, y0: 0, x1: 12, y1: 8 },
    layer: "M1",
    shapes: [S("P", "M1", 0, 0, 5, 5), S("Q", "M1", 5, 1, 9, 4)],
    minSpace: { M1: 2 },
  },
  // examples/ex_equal_limit.json — gap == limit PASSES (strict <)
  equal: {
    chip: { x0: 0, y0: 0, x1: 12, y1: 6 },
    layer: "M1",
    shapes: [S("E", "M1", 0, 0, 4, 3), S("F", "M1", 6, 0, 8, 3)],
    minSpace: { M1: 2 },
  },
  // examples/ex_limit_flip.json — limit 4 flips B-D (gap 3) to a violation
  limitflip: {
    chip: { x0: 0, y0: 0, x1: 24, y1: 16 },
    layer: "M1",
    shapes: [S("A", "M1", 2, 2, 10, 6), S("B", "M1", 11, 2, 15, 5), S("D", "M1", 18, 2, 19, 8)],
    minSpace: { M1: 4 },
  },
  // examples/ex_multi_pair.json — marker list order follows input pair order (i < j)
  multi: {
    chip: { x0: 0, y0: 0, x1: 12, y1: 4 },
    layer: "M1",
    shapes: [S("S1", "M1", 0, 0, 2, 2), S("S2", "M1", 3, 0, 5, 2), S("S3", "M1", 6, 0, 8, 2)],
    minSpace: { M1: 2 },
  },
  // examples/ex_cross_layer.json — the layer filter runs first; cross-layer pairs never form
  cross: {
    chip: { x0: 0, y0: 0, x1: 16, y1: 12 },
    layer: "M1",
    shapes: [
      S("A", "M1", 0, 0, 6, 6),
      S("B", "M1", 10, 0, 14, 6),
      S("C", "M2", 2, 2, 8, 8),
      S("W", "VIA", 1, 1, 3, 3),
    ],
    minSpace: { M1: 2, M2: 2 },
  },
};

export const INSTANCE_IDS = Object.keys(INSTANCES);

export function cloneShapes(shapes) {
  return shapes.map((s) => ({ ...s }));
}

// ---------------- the written rules (checker docstring rules 1-8) ----------------

/** Rule 3: strict y-interval overlap. Y-touching (b.y0 == a.y1) is NOT overlap. */
export function projectsOverlap(a, b) {
  return a.y0 < b.y1 && b.y0 < a.y1;
}

/**
 * Rule 4: gap between the facing vertical edges; null when the y-projections miss.
 * 0 when x-touching or x-overlapping — and touching VIOLATES (0 < min_space).
 */
export function horizGap(a, b) {
  if (!projectsOverlap(a, b)) return null;
  if (a.x1 <= b.x0) return b.x0 - a.x1;
  if (b.x1 <= a.x0) return a.x0 - b.x1;
  return 0;
}

/**
 * Rules 1, 2, 5, 6, 7: all space markers on `layer`, in input pair order (i < j),
 * shapes ordered [left, right] by x0 (tie: input order), marker only when gap < limit.
 */
export function matchSpace(shapes, minSpace, layer = "M1") {
  const limit = minSpace[layer];
  if (limit == null) return [];
  const layerShapes = shapes.filter((s) => s.layer === layer);
  const markers = [];
  for (let i = 0; i < layerShapes.length; i++) {
    for (let j = i + 1; j < layerShapes.length; j++) {
      const a = layerShapes[i];
      const b = layerShapes[j];
      const gap = horizGap(a, b);
      if (gap == null || gap >= limit) continue;
      const left = a.x0 <= b.x0 ? a : b;
      const right = a.x0 <= b.x0 ? b : a;
      markers.push({ type: "space", layer, shapes: [left.id, right.id], value: gap, limit });
    }
  }
  return markers;
}

// ---------------- view functions (the pedagogy widgets are pure views of these) ----------------

/**
 * Every candidate pair on `layer` in input order (i < j): strict y-overlap?, gap, limit,
 * verdict ("violation" | "pass" | "not-neighbors" | "no-rule"). The pair trace table.
 */
export function pairTrace(shapes, minSpace, layer = "M1") {
  const limit = minSpace[layer] ?? null;
  const layerShapes = shapes.filter((s) => s.layer === layer);
  const rows = [];
  for (let i = 0; i < layerShapes.length; i++) {
    for (let j = i + 1; j < layerShapes.length; j++) {
      const a = layerShapes[i];
      const b = layerShapes[j];
      const overlap = projectsOverlap(a, b);
      const gap = horizGap(a, b);
      const verdict =
        gap == null ? "not-neighbors" : limit == null ? "no-rule" : gap < limit ? "violation" : "pass";
      rows.push({ a: a.id, b: b.id, overlap, gap, limit, verdict });
    }
  }
  return rows;
}

/**
 * The match replayed one pair at a time (the replay stepper). Step k holds the pair examined
 * at step k, its gap and verdict, and the markers accumulated so far; the final step's
 * markers equal matchSpace (tests assert it).
 */
export function matchPrefixes(shapes, minSpace, layer = "M1") {
  const limit = minSpace[layer] ?? null;
  const rows = pairTrace(shapes, minSpace, layer);
  const steps = [{ k: 0, pair: null, gap: null, verdict: null, markers: [] }];
  const markers = [];
  rows.forEach((r, idx) => {
    if (r.verdict === "violation") {
      const a = shapes.find((s) => s.id === r.a);
      const b = shapes.find((s) => s.id === r.b);
      const left = a.x0 <= b.x0 ? a : b;
      const right = a.x0 <= b.x0 ? b : a;
      markers.push({ type: "space", layer, shapes: [left.id, right.id], value: r.gap, limit });
    }
    steps.push({
      k: idx + 1,
      pair: [r.a, r.b],
      gap: r.gap,
      verdict: r.verdict,
      markers: markers.map((m) => ({ ...m, shapes: [...m.shapes] })),
    });
  });
  return steps;
}

/**
 * The min_space trade-off slider view: markers at the slider limit vs the rule limit, and
 * the pairs whose verdict FLIPS between the two (the live badge names them).
 */
export function limitScan(shapes, minSpace, layer, sliderLimit) {
  const ruleLimit = minSpace[layer] ?? null;
  const atRule = matchSpace(shapes, minSpace, layer);
  const atSlider = matchSpace(shapes, { ...minSpace, [layer]: sliderLimit }, layer);
  const flips = [];
  if (ruleLimit != null) {
    for (const r of pairTrace(shapes, minSpace, layer)) {
      if (r.gap == null) continue;
      const atR = r.gap < ruleLimit;
      const atS = r.gap < sliderLimit;
      if (atR !== atS) flips.push({ pair: [r.a, r.b], gap: r.gap, atRule: atR, atSlider: atS });
    }
  }
  return {
    ruleLimit,
    sliderLimit,
    countRule: atRule.length,
    countSlider: atSlider.length,
    markersSlider: atSlider,
    flips,
  };
}

/**
 * The live rule checklist for one pair: each pipeline stage as a true/false flag
 * (same layer -> strict y-overlap -> gap measured -> gap < limit).
 */
export function pairChecklist(shapes, layer, limit, idA, idB) {
  const a = shapes.find((s) => s.id === idA);
  const b = shapes.find((s) => s.id === idB);
  if (!a || !b) return null;
  const sameLayer = a.layer === layer && b.layer === layer;
  const overlap = sameLayer && projectsOverlap(a, b);
  const gap = sameLayer ? horizGap(a, b) : null;
  return {
    a: idA,
    b: idB,
    sameLayer,
    overlap,
    gapKnown: gap != null,
    gap,
    underLimit: gap != null && limit != null && gap < limit,
    limit,
  };
}

// ---------------- canvas mapping (pure; mirrors worldToScreen in pattern-matching-core.js) ----------------

export const CANVAS_PAD = 28;

export function canvasTransform(chip, W, H) {
  const sx = (W - 2 * CANVAS_PAD) / (chip.x1 - chip.x0);
  const sy = (H - 2 * CANVAS_PAD) / (chip.y1 - chip.y0);
  const s = Math.min(sx, sy);
  const ox = CANVAS_PAD + ((W - 2 * CANVAS_PAD) - s * (chip.x1 - chip.x0)) / 2;
  const oy = CANVAS_PAD + ((H - 2 * CANVAS_PAD) - s * (chip.y1 - chip.y0)) / 2;
  return { s, ox, oy };
}

/** chip coords -> CSS-pixel point inside the canvas (same mapping the core draws with). */
export function chipToCanvas(chip, x, y, W, H) {
  const t = canvasTransform(chip, W, H);
  return { px: t.ox + (x - chip.x0) * t.s, py: t.oy + (chip.y1 - y) * t.s };
}

// ---------------- lab state and learner actions ----------------

/**
 * Lab state. Flags:
 *  - acted:    set by any genuine learner action (pick / record / clear) since the last
 *              reset — the userActed gate every challenge check requires
 *  - revealed: sticky once the study Reveal is used; only Reset/Start clears it
 *  - dirty:    sticky once any learner action happens after the study reveal
 *  - measured: log of every completed pair measurement (verdict included)
 *  - markers:  the LEARNER-RECORDED marker list — the only build artifact checks read
 * Challenges require noStudy (!revealed && !dirty) AND acted AND their specific state.
 * Nothing passes on page load, on Start (preset) or from the study reveal.
 */
export function createState(instanceId = "canonical") {
  const s = {
    instanceId,
    shapes: null,
    chip: null,
    layer: null,
    minSpace: null,
    picks: [],
    measurement: null,
    measured: [],
    markers: [],
    acted: false,
    revealed: false,
    dirty: false,
    clears: 0,
  };
  resetState(s, instanceId);
  return s;
}

export function resetState(s, instanceId = s.instanceId) {
  const inst = INSTANCES[instanceId];
  if (!inst) throw new Error(`unknown instance ${instanceId}`);
  s.instanceId = instanceId;
  s.shapes = cloneShapes(inst.shapes);
  s.chip = { ...inst.chip };
  s.layer = inst.layer;
  s.minSpace = { ...inst.minSpace };
  s.picks = [];
  s.measurement = null;
  s.measured = [];
  s.markers = [];
  s.acted = false;
  s.revealed = false;
  s.dirty = false;
  s.clears = 0;
}

/**
 * Measure one picked pair against the rule layer. Verdicts:
 *  "off-layer"      — not both shapes on the rule layer: never paired (layer filter first)
 *  "no-rule"        — the rule layer has no min_space rule: skipped
 *  "not-neighbors"  — no strict y-projection overlap: no facing edges, no gap
 *  "pass"           — gap >= limit: no marker
 *  "violation"      — gap < limit: a marker the learner may record
 */
export function measurePair(shapes, minSpace, layer, idA, idB) {
  const a = shapes.find((s) => s.id === idA);
  const b = shapes.find((s) => s.id === idB);
  if (!a || !b || idA === idB) return null;
  const limit = minSpace[layer] ?? null;
  const base = { a: idA, b: idB, layer, limit };
  if (a.layer !== layer || b.layer !== layer) return { ...base, verdict: "off-layer", gap: null };
  if (limit == null) return { ...base, verdict: "no-rule", gap: null };
  const gap = horizGap(a, b);
  if (gap == null) return { ...base, verdict: "not-neighbors", gap: null };
  return { ...base, verdict: gap < limit ? "violation" : "pass", gap };
}

/**
 * Learner picks a shape (canvas click or shape button). Two picks complete a measurement:
 * the measurer verdict is stored in state.measurement and logged in state.measured, and the
 * picks clear so the next two clicks form the next pair. Clicking a picked shape unpicks it.
 */
export function pickShape(s, id) {
  if (!s.shapes.some((x) => x.id === id)) return false;
  s.acted = true;
  if (s.revealed) s.dirty = true;
  if (s.picks.includes(id)) {
    s.picks = s.picks.filter((x) => x !== id);
    return true;
  }
  s.picks.push(id);
  if (s.picks.length === 2) {
    const m = measurePair(s.shapes, s.minSpace, s.layer, s.picks[0], s.picks[1]);
    s.measurement = m;
    if (m) s.measured.push(m);
    s.picks = [];
  }
  return true;
}

/** [left, right] by x0 (tie: input order) — the same ordering matchSpace uses. */
function orderedPairIds(shapes, idA, idB) {
  const a = shapes.find((s) => s.id === idA);
  const b = shapes.find((s) => s.id === idB);
  const ia = shapes.indexOf(a);
  const ib = shapes.indexOf(b);
  const aFirst = a.x0 < b.x0 || (a.x0 === b.x0 && ia <= ib);
  return aFirst ? [a.id, b.id] : [b.id, a.id];
}

/**
 * Learner records the marker for the current measurement. Only a "violation" measurement can
 * be recorded; the marker's shapes/value/limit come from the model's measurement (the learner
 * never types numbers). Recording the same pair twice is refused (no duplicates).
 */
export function recordMarker(s) {
  s.acted = true;
  if (s.revealed) s.dirty = true;
  const m = s.measurement;
  if (!m || m.verdict !== "violation") return false;
  const marker = {
    type: "space",
    layer: m.layer,
    shapes: orderedPairIds(s.shapes, m.a, m.b),
    value: m.gap,
    limit: m.limit,
  };
  const dup = s.markers.some(
    (x) => x.layer === marker.layer && x.shapes[0] === marker.shapes[0] && x.shapes[1] === marker.shapes[1]
  );
  if (dup) return false;
  s.markers.push(marker);
  return true;
}

/** Learner clears the recorded marker list (a genuine edit; counted for the checks). */
export function clearMarkers(s) {
  s.acted = true;
  if (s.revealed) s.dirty = true;
  s.markers = [];
  s.clears += 1;
}

/** Study reveal: show the golden markers; taints the attempt until Reset/Start. */
export function applyReveal(s) {
  s.revealed = true;
  s.dirty = true;
}

// ---------------- challenges (pure checks; texts live in single-layer-edge-pair-strings.js) ----------------

function normMarkers(ms) {
  return ms.map((m) => [m.type, m.layer, [...m.shapes], m.value, m.limit]);
}

/** Ordered deep-equal of two marker lists (parity compares ordered lists, never sets). */
export function markersEqual(a, b) {
  return JSON.stringify(normMarkers(a)) === JSON.stringify(normMarkers(b));
}

const noStudy = (s) => !s.revealed && !s.dirty;
const meas = (s, a, b) =>
  s.measured.find((m) => (m.a === a && m.b === b) || (m.a === b && m.b === a));
const golden = (s) => matchSpace(s.shapes, s.minSpace, s.layer);
const allMeasured = (s, pairs) => pairs.every(([a, b]) => meas(s, a, b));

/**
 * 10 challenges (2 Intro / 4 Practice / 4 Stretch). Every check requires the userActed gate
 * (s.acted), a clean state (no study reveal) and learner-produced state: a measurement the
 * learner made, or the learner-recorded marker list deep-equal to the model-computed golden.
 * Nothing passes on load, on Start, from a preset or from the study reveal; setup() only
 * resets the state — it never measures or records anything.
 */
export const CHALLENGES = [
  {
    id: "measure-ab",
    level: "Initiation",
    instance: "canonical",
    check: (s) => {
      const m = meas(s, "A", "B");
      return noStudy(s) && s.acted && !!m && m.verdict === "violation" && m.gap === 1 && m.limit === 2;
    },
  },
  {
    id: "measure-bd-pass",
    level: "Initiation",
    instance: "canonical",
    check: (s) => {
      const m = meas(s, "B", "D");
      return noStudy(s) && s.acted && !!m && m.verdict === "pass" && m.gap === 3 && m.limit === 2;
    },
  },
  {
    id: "record-ab",
    level: "Pratique",
    instance: "canonical",
    check: (s) => noStudy(s) && s.acted && !!meas(s, "A", "B") && markersEqual(s.markers, golden(s)),
  },
  {
    id: "golden-all-pairs",
    level: "Pratique",
    instance: "canonical",
    check: (s) =>
      noStudy(s) &&
      s.acted &&
      allMeasured(s, [["A", "B"], ["A", "D"], ["B", "D"]]) &&
      markersEqual(s.markers, golden(s)),
  },
  {
    id: "ytouch-not-neighbor",
    level: "Pratique",
    instance: "ytouch",
    check: (s) => {
      const m = meas(s, "P", "Q");
      return (
        noStudy(s) && s.acted && !!m && m.verdict === "not-neighbors" && m.gap === null && s.markers.length === 0
      );
    },
  },
  {
    id: "touching-violates",
    level: "Pratique",
    instance: "touching",
    check: (s) => {
      const m = meas(s, "P", "Q");
      return (
        noStudy(s) &&
        s.acted &&
        !!m &&
        m.verdict === "violation" &&
        m.gap === 0 &&
        markersEqual(s.markers, golden(s))
      );
    },
  },
  {
    id: "equal-limit-passes",
    level: "Approfondissement",
    instance: "equal",
    check: (s) => {
      const m = meas(s, "E", "F");
      return (
        noStudy(s) && s.acted && !!m && m.verdict === "pass" && m.gap === 2 && s.markers.length === 0
      );
    },
  },
  {
    id: "limit-flip",
    level: "Approfondissement",
    instance: "limitflip",
    check: (s) =>
      noStudy(s) &&
      s.acted &&
      allMeasured(s, [["A", "B"], ["A", "D"], ["B", "D"]]) &&
      markersEqual(s.markers, golden(s)),
  },
  {
    id: "multi-pair-order",
    level: "Approfondissement",
    instance: "multi",
    check: (s) => noStudy(s) && s.acted && markersEqual(s.markers, golden(s)),
  },
  {
    id: "cross-layer-never",
    level: "Approfondissement",
    instance: "cross",
    check: (s) => {
      const m = meas(s, "A", "C");
      return noStudy(s) && s.acted && !!m && m.verdict === "off-layer" && s.markers.length === 0;
    },
  },
];

export const CHALLENGE_IDS = CHALLENGES.map((c) => c.id);
