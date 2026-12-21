/**
 * single-layer-edge-pair.js — UI for the Lab 03 "Single-layer edge-pair (space)" browser lab.
 * This file only renders and wires events: every rule, state and challenge check lives in
 * the pure model single-layer-edge-pair-lab-model.js, every label in
 * single-layer-edge-pair-strings.js. Shared chrome (createChallengeLab / el / metricsBlock)
 * and the canvas drawing (drawPatternMatching / hitShape) are imported read-only from
 * platform/assets/. The shared interactive pattern lab framework is deliberately NOT used:
 * it injects later-lab widgets and a shared goldens line into the page (Gate 0 section 3b).
 *
 * The five pedagogy widgets below are PURE VIEWS of the model: their controls (slider,
 * stepper) only change UI-only variables and never touch the challenge state — tests assert
 * the state is byte-identical before and after operating every widget.
 */

import { createChallengeLab, el, metricsBlock } from "../../assets/clustering-ui.js";
import { drawPatternMatching, hitShape } from "../../assets/pattern-matching-core.js";
import * as M from "./single-layer-edge-pair-lab-model.js";
import { STRINGS, DEFAULT_LANG } from "./single-layer-edge-pair-strings.js";

const q = new URLSearchParams(location.search).get("lang");
const LANG = q === "fr" || q === "zh" ? q : DEFAULT_LANG;
const S = STRINGS[LANG];

/** Fill a "{placeholder}" template from a map (numbers come from the model, not the strings). */
const fill = (tpl, map) => String(tpl).replace(/\{(\w+)\}/g, (_, k) => (map[k] != null ? map[k] : ""));

function escHtml(s) {
  return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

const root = document.getElementById("lab-root");
const state = M.createState("canonical");

// UI-only view state for the pedagogy widgets (never part of the challenge state)
let sliderLimit = null; // min_space trade-off slider value (null = the instance's rule limit)
let replayStep = 0; // match replay stepper position
let lastInstance = state.instanceId;
let labCtx = null;
let replayTimer = 0;

function viewLine() {
  if (state.revealed) return S.view.revealed;
  if (state.dirty) return S.view.dirty;
  return S.view.yours;
}

function markerListText(markers) {
  return markers.map((m) => `${m.shapes.join("–")} (v${m.value}, l${m.limit})`).join(", ");
}

/* ---------------- interactive pedagogy widgets (pure views of the model) ----------------
 * min_space trade-off slider with a live flip badge · pair trace table · match replay
 * stepper · live rule checklist · keep-out / excluded forbidden zones on the canvas.
 * All strings come from S.widgets. */

const WIDGET_CSS = `
.lab-widgets { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 12px; margin-top: 14px; }
.lab-widgets .widget { min-width: 0; }
.lab-widgets .panel-body { padding: 10px 12px; }
.limit-row { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.limit-row input[type="range"] { flex: 1 1 140px; min-width: 120px; }
.limit-val { font-family: var(--mono, ui-monospace, monospace); font-weight: 700; }
.wline { margin: 6px 0 0; font-size: 0.92rem; }
.winner { display: inline-block; margin-top: 8px; padding: 4px 10px; border-radius: 999px; font-weight: 700; border: 2px solid var(--accent, #0f6b5c); color: var(--accent, #0f6b5c); }
.rule-bar { display: flex; flex-wrap: wrap; gap: 6px; }
.rule { padding: 3px 10px; border-radius: 999px; border: 1.5px solid var(--line, #d5cdc0); font-family: var(--mono, ui-monospace, monospace); font-size: 0.8rem; font-weight: 700; }
.rule.ok { border-color: var(--ok, #1f7a4c); color: var(--ok, #1f7a4c); }
.rule.bad { border-color: var(--err, #a33b3b); color: var(--err, #a33b3b); text-decoration: line-through; }
.replay-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 8px; }
.replay-label { font-size: 0.92rem; margin: 6px 0 0; }
.lab-widgets details.widget > summary { cursor: pointer; font-weight: 700; padding: 10px 12px; }
.trace-table { border-collapse: collapse; width: 100%; font-size: 0.85rem; margin-top: 8px; display: block; overflow-x: auto; }
.trace-table th, .trace-table td { border-bottom: 1px solid var(--line, #d5cdc0); padding: 3px 8px; text-align: left; vertical-align: top; }
.trace-table td.v-violation { color: var(--err, #a33b3b); font-weight: 700; }
.trace-table td.v-pass { color: var(--ok, #1f7a4c); }
`;

function injectWidgetStyles() {
  if (document.getElementById("lab-widget-styles")) return;
  const s = document.createElement("style");
  s.id = "lab-widget-styles";
  s.textContent = WIDGET_CSS;
  document.head.appendChild(s);
}

/** Hatched, dashed-border rectangle (keep-out band or excluded shape) on the canvas. */
function hatchRect(g, x, y, w, h, dpr, color, tag) {
  if (w <= 0 || h <= 0) return;
  g.save();
  g.beginPath();
  g.rect(x, y, w, h);
  g.clip();
  g.strokeStyle = color.replace(/[\d.]+\)$/, "0.45)");
  g.lineWidth = 1.4 * dpr;
  for (let d = -h; d < w + h; d += 7 * dpr) {
    g.beginPath();
    g.moveTo(x + d, y + h);
    g.lineTo(x + d + h, y);
    g.stroke();
  }
  g.restore();
  g.strokeStyle = color;
  g.lineWidth = 2 * dpr;
  g.setLineDash([6 * dpr, 4 * dpr]);
  g.strokeRect(x, y, w, h);
  g.setLineDash([]);
  if (tag) {
    g.fillStyle = color;
    g.font = `700 ${Math.max(10, 11 * dpr)}px sans-serif`;
    g.textAlign = "left";
    g.textBaseline = "top";
    g.fillText(tag, x + 4 * dpr, y + 3 * dpr);
  }
}

/**
 * Forbidden zones, drawn over the core's drawing: (1) the min_space keep-out band (size
 * `limit` along the vertical edges of every rule-layer shape — a neighbor whose facing edge
 * lands inside the band violates; (2) shapes NOT on the rule layer, hatched and tagged as
 * excluded — the layer filter runs first, they are never paired.
 */
function drawForbiddenZones(canvas) {
  if (!canvas) return;
  const g = canvas.getContext("2d");
  const rect = canvas.getBoundingClientRect();
  if (!rect.width) return;
  const dpr = canvas.width / rect.width;
  const W = canvas.clientWidth;
  const H = canvas.clientHeight;
  const chip = state.chip;
  const limit = state.minSpace[state.layer];
  const toPx = (x, y) => {
    const p = M.chipToCanvas(chip, x, y, W, H);
    return { x: p.px * dpr, y: p.py * dpr };
  };
  if (limit != null) {
    for (const s of state.shapes) {
      if (s.layer !== state.layer) continue;
      const bands = [
        [s.x0 - limit, s.x0, false],
        [s.x1, s.x1 + limit, true],
      ];
      for (const [bx0, bx1, tagIt] of bands) {
        const x0 = Math.max(chip.x0, bx0);
        const x1 = Math.min(chip.x1, bx1);
        if (x1 <= x0) continue;
        const a = toPx(x0, s.y1);
        const b = toPx(x1, s.y0);
        hatchRect(
          g, a.x, a.y, b.x - a.x, b.y - a.y, dpr,
          "rgba(224, 159, 62, 0.95)",
          tagIt ? fill(S.widgets.zone.bandTag, { limit }) : null
        );
      }
    }
  }
  for (const s of state.shapes) {
    if (s.layer === state.layer) continue;
    const a = toPx(s.x0, s.y1);
    const b = toPx(s.x1, s.y0);
    hatchRect(
      g, a.x, a.y, b.x - a.x, b.y - a.y, dpr,
      "rgba(108, 117, 125, 0.95)",
      fill(S.widgets.zone.excludedTag, { layer: s.layer })
    );
  }
}

function limitPanel() {
  const w = S.widgets.limit;
  const ruleLimit = state.minSpace[state.layer];
  const slider = sliderLimit ?? ruleLimit;
  const scan = M.limitScan(state.shapes, state.minSpace, state.layer, slider);
  const list = scan.markersSlider.length ? markerListText(scan.markersSlider) : w.listNone;
  const flips = scan.flips
    .map((f) =>
      fill(f.atRule ? w.flipToPass : w.flipToViolation, {
        pair: f.pair.join("–"),
        gap: f.gap,
        rule: scan.ruleLimit,
        slider,
      })
    )
    .join("; ");
  const badge = scan.flips.length
    ? fill(w.badgeFlip, { flips })
    : fill(w.badgeSame, { rule: scan.ruleLimit, slider });
  const panel = el("div", { className: "panel widget", id: "lab-limit" });
  panel.innerHTML = `
    <div class="panel-head"><h2>${escHtml(fill(w.title, { layer: state.layer }))}</h2></div>
    <div class="panel-body">
      <div class="limit-row">
        <label for="limit-slider">${escHtml(w.slider)}</label>
        <input type="range" id="limit-slider" min="1" max="10" step="1" value="${slider}">
        <span class="limit-val" id="limit-val">${escHtml(fill(w.value, { slider }))}</span>
        <button type="button" class="btn btn-ghost" id="limit-quick">${escHtml(fill(w.quick, { rule: ruleLimit }))}</button>
      </div>
      <p class="wline" id="limit-rule-line">${escHtml(fill(w.ruleLine, { rule: scan.ruleLimit, count: scan.countRule }))}</p>
      <p class="wline" id="limit-slider-line">${escHtml(fill(w.sliderLine, { slider, count: scan.countSlider, list }))}</p>
      <span class="winner" id="limit-badge">${escHtml(badge)}</span>
    </div>`;
  panel.querySelector("#limit-slider").addEventListener("input", (e) => {
    sliderLimit = +e.target.value;
    labCtx.rerender();
  });
  panel.querySelector("#limit-quick").addEventListener("click", () => {
    sliderLimit = null;
    labCtx.rerender();
  });
  return panel;
}

function tracePanel() {
  const w = S.widgets.trace;
  const rows = M.pairTrace(state.shapes, state.minSpace, state.layer);
  const trs = rows
    .map(
      (r) =>
        `<tr><td><b>${escHtml(r.a)}–${escHtml(r.b)}</b></td>` +
        `<td>${escHtml(r.overlap ? w.yes : w.no)}</td>` +
        `<td>${r.gap == null ? escHtml(w.gapNone) : r.gap}</td>` +
        `<td>${r.limit == null ? escHtml(w.gapNone) : r.limit}</td>` +
        `<td class="v-${escHtml(r.verdict)}">${escHtml(w.verdicts[r.verdict] || r.verdict)}</td></tr>`
    )
    .join("");
  const panel = el("details", { className: "panel widget", id: "lab-trace" });
  panel.innerHTML = `
    <summary>${escHtml(fill(w.title, { layer: state.layer }))}</summary>
    <div class="panel-body">
      <table class="trace-table" id="trace-table"><thead><tr>
        <th>${escHtml(w.pair)}</th><th>${escHtml(w.overlap)}</th><th>${escHtml(w.gap)}</th>
        <th>${escHtml(w.limit)}</th><th>${escHtml(w.verdict)}</th>
      </tr></thead><tbody>${trs}</tbody></table>
    </div>`;
  return panel;
}

function replayPanel() {
  const w = S.widgets.replay;
  const steps = M.matchPrefixes(state.shapes, state.minSpace, state.layer);
  replayStep = Math.max(0, Math.min(steps.length - 1, replayStep));
  const st = steps[replayStep];
  const n = steps.length - 1;
  const limit = state.minSpace[state.layer];
  let label;
  if (st.k === 0) {
    label = fill(w.step0, { n });
  } else {
    const what =
      st.verdict === "violation"
        ? fill(w.whatViolation, { gap: st.gap, limit })
        : st.verdict === "pass"
          ? fill(w.whatPass, { gap: st.gap, limit })
          : w.whatNotNeighbors;
    label = fill(w.step, { k: st.k, n, a: st.pair[0], b: st.pair[1], what, m: st.markers.length });
  }
  const panel = el("div", { className: "panel widget", id: "lab-replay" });
  panel.innerHTML = `
    <div class="panel-head"><h2>${escHtml(w.title)}</h2></div>
    <div class="panel-body">
      <p class="replay-label" id="replay-label">${escHtml(label)}</p>
      <div class="replay-row">
        <button type="button" class="btn btn-ghost" id="replay-prev">${escHtml(w.prev)}</button>
        <button type="button" class="btn btn-ghost" id="replay-next">${escHtml(w.next)}</button>
        <button type="button" class="btn btn-secondary" id="replay-play">${escHtml(w.play)}</button>
      </div>
    </div>`;
  panel.querySelector("#replay-prev").addEventListener("click", () => {
    replayStep = Math.max(0, replayStep - 1);
    labCtx.rerender();
  });
  panel.querySelector("#replay-next").addEventListener("click", () => {
    replayStep = Math.min(steps.length - 1, replayStep + 1);
    labCtx.rerender();
  });
  panel.querySelector("#replay-play").addEventListener("click", () => {
    clearInterval(replayTimer);
    replayStep = 0;
    labCtx.rerender();
    replayTimer = setInterval(() => {
      replayStep += 1;
      if (replayStep >= steps.length - 1) {
        replayStep = steps.length - 1;
        clearInterval(replayTimer);
      }
      labCtx.rerender();
    }, 800);
  });
  return panel;
}

function rulesPanel() {
  const w = S.widgets.rules;
  const m = state.measurement;
  const limit = state.minSpace[state.layer];
  const panel = el("div", { className: "panel widget", id: "lab-rules" });
  let body;
  if (!m) {
    body = `<p class="wline" id="rule-idle">${escHtml(w.idle)}</p>`;
  } else {
    const c = M.pairChecklist(state.shapes, state.layer, limit, m.a, m.b);
    const defs = [
      ["LAYER", c.sameLayer],
      ["Y_OVERLAP", c.overlap],
      ["GAP", c.gapKnown],
      ["LIMIT", c.underLimit],
    ];
    const badges = defs
      .map(([k, ok]) => {
        const title = fill(w.titles[k], { layer: state.layer, gap: c.gap, limit });
        const word = ok ? w.ok : w.bad;
        return `<span class="rule ${ok ? "ok" : "bad"}" title="${escHtml(title)}">${escHtml(w.badges[k])} — ${escHtml(word)}</span>`;
      })
      .join("");
    body = `<div class="rule-bar" id="rule-bar">${badges}</div>`;
  }
  panel.innerHTML = `
    <div class="panel-head"><h2>${escHtml(w.title)}</h2></div>
    <div class="panel-body">${body}</div>`;
  return panel;
}

function renderWidgets(ctx) {
  injectWidgetStyles();
  const old = root.querySelector("#lab-widgets");
  if (old) old.remove(); // the shared chrome re-calls renderWorkspace on resize without clearing root
  const host = el("div", { className: "lab-widgets", id: "lab-widgets" });
  host.append(limitPanel(), tracePanel(), replayPanel(), rulesPanel());
  root.append(host);
}

labCtx = createChallengeLab(root, {
  starterButtonLabel: S.starterButton,
  idlePromptHtml: S.idlePrompt,
  starterHtml: fill(S.starterNote, {
    bridge: S.introBridge,
    hook: S.handoffHook,
    chipW: M.INSTANCES.canonical.chip.x1 - M.INSTANCES.canonical.chip.x0,
    chipH: M.INSTANCES.canonical.chip.y1 - M.INSTANCES.canonical.chip.y0,
    shapeList: M.INSTANCES.canonical.shapes.map((s) => `${s.id}/${s.layer}`).join(", "),
    layer: M.INSTANCES.canonical.layer,
    limit: M.INSTANCES.canonical.minSpace[M.INSTANCES.canonical.layer],
  }),
  loadStarter() {
    M.resetState(state, state.instanceId);
  },
  challenges: M.CHALLENGES.map((ch) => {
    const t = S.challenges[ch.id];
    return {
      id: ch.id,
      title: t.title,
      level: ch.level,
      prompt: t.prompt,
      hint: t.hint,
      setup() {
        M.resetState(state, ch.instance);
      },
      check: () => ch.check(state),
    };
  }),
  extraActions(ctx) {
    const btns = [];
    for (const s of state.shapes) {
      btns.push(
        el("button", {
          className: "btn " + (state.picks.includes(s.id) ? "btn-primary" : "btn-secondary"),
          type: "button",
          text: s.id,
          onClick: () => {
            M.pickShape(state, s.id);
            ctx.rerender();
          },
        })
      );
    }
    btns.push(
      el("button", {
        className: "btn btn-primary",
        type: "button",
        text: S.buttons.record,
        onClick: () => {
          M.recordMarker(state);
          ctx.rerender();
        },
      }),
      el("button", {
        className: "btn btn-ghost",
        type: "button",
        text: S.buttons.clear,
        onClick: () => {
          M.clearMarkers(state);
          ctx.rerender();
        },
      }),
      el("button", {
        className: "btn btn-secondary",
        type: "button",
        text: S.buttons.reset,
        onClick: () => {
          M.resetState(state, state.instanceId);
          ctx.rerender();
        },
      }),
      el("button", {
        className: "btn btn-ghost",
        type: "button",
        text: S.buttons.reveal,
        onClick: () => {
          M.applyReveal(state);
          ctx.rerender();
        },
      })
    );
    return btns;
  },
  renderWorkspace(ctx) {
    if (state.instanceId !== lastInstance) {
      lastInstance = state.instanceId;
      sliderLimit = null;
      replayStep = 0;
    }
    drawPatternMatching(ctx.canvas, {
      shapes: state.shapes,
      chip: state.chip,
      selected: state.picks.length ? state.picks[state.picks.length - 1] : null,
      highlight: state.measurement ? [state.measurement.a, state.measurement.b] : state.picks,
      markers: state.markers,
    });
    drawForbiddenZones(ctx.canvas);

    ctx.canvas.onclick = (ev) => {
      const id = hitShape(state.shapes, ctx.canvas, ev.clientX, ev.clientY, state.chip);
      if (id) {
        M.pickShape(state, id);
        ctx.rerender();
      }
    };

    const limit = state.minSpace[state.layer];
    const m = state.measurement;
    const mKey = !m
      ? "none"
      : m.verdict === "violation"
        ? "violation"
        : m.verdict === "pass"
          ? "pass"
          : m.verdict === "not-neighbors"
            ? "notNeighbors"
            : m.verdict === "off-layer"
              ? "offLayer"
              : "noRule";
    const lines = [
      fill(S.metrics.instance, {
        name: S.instances[state.instanceId],
        chipW: state.chip.x1 - state.chip.x0,
        chipH: state.chip.y1 - state.chip.y0,
        layer: state.layer,
        limit,
      }),
      state.picks.length
        ? fill(S.metrics.picks, { picks: state.picks.join(", ") })
        : S.metrics.picksNone,
      fill(S.metrics.measurement[mKey], {
        a: m ? m.a : "",
        b: m ? m.b : "",
        gap: m ? m.gap : "",
        limit: m ? m.limit : "",
        layer: state.layer,
      }),
      state.markers.length
        ? fill(S.metrics.markers, { n: state.markers.length, list: markerListText(state.markers) })
        : S.metrics.markersNone,
    ];
    if (state.revealed) {
      const golden = M.matchSpace(state.shapes, state.minSpace, state.layer);
      lines.push(
        fill(S.metrics.goldenLine, {
          list: golden.length ? markerListText(golden) : S.metrics.markersNone,
        })
      );
    }
    lines.push(
      fill(S.metrics.view, { view: viewLine() }),
      fill(S.metrics.acted, { acted: state.acted ? S.metrics.actedYes : S.metrics.actedNo }),
      S.metrics.tip
    );
    ctx.metrics.innerHTML = "";
    ctx.metrics.append(metricsBlock(lines));
    renderWidgets(ctx);
  },
});

// Debug handle for the automated tests (read-only view of the state).
window.__lab = {
  state: () => ({
    instanceId: state.instanceId,
    shapes: M.cloneShapes(state.shapes),
    chip: { ...state.chip },
    layer: state.layer,
    minSpace: { ...state.minSpace },
    picks: [...state.picks],
    measurement: state.measurement ? { ...state.measurement } : null,
    measured: state.measured.map((x) => ({ ...x })),
    markers: state.markers.map((x) => ({ ...x, shapes: [...x.shapes] })),
    acted: state.acted,
    revealed: state.revealed,
    dirty: state.dirty,
    clears: state.clears,
  }),
  model: M,
  strings: S,
  ui: {
    get sliderLimit() {
      return sliderLimit;
    },
    get replayStep() {
      return replayStep;
    },
  },
};
