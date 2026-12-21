#!/usr/bin/env python3
"""Lab 03 (learn_pattern_matching / module01-03-single-layer-edge-pair) golden self-check.

Reference implementation of single-layer edge-pair SPACE matching, with the exact written rules
(the Gate 0 verified parity semantics, locked here as unit tests):

1. Layer filter first: only shapes with shape["layer"] == layer are paired; cross-layer pairs
   never form. A layer with no min_space rule yields [] (the layer is skipped).
2. Pairs are iterated in input order (i < j) over the layer's shapes in input order.
3. A pair is a candidate only when the y-projections overlap STRICTLY:
   a["y0"] < b["y1"] and b["y0"] < a["y1"].  Y-touching (b["y0"] == a["y1"]) is NOT overlap,
   so y-touching shapes are not neighbors.  (The course helper is named projects_overlap_x but
   tests Y intervals; the semantics above are what both twins implement.)
4. horiz_gap: None when the y-projections miss; b.x0 - a.x1 when a is left of b
   (a.x1 <= b.x0); the mirror a.x0 - b.x1 when b is left of a; 0 when x-touching or
   x-overlapping.  Touching therefore VIOLATES whenever min_space > 0 (0 < limit).
5. A marker is produced only when gap < min_space[layer] (STRICT: gap == limit passes).
6. Marker shapes are ordered [left, right] by x0 (tie: input order), whatever the input order.
7. Marker schema: {"type": "space", "layer": layer, "shapes": [left, right],
   "value": gap, "limit": min_space[layer]};  the marker list follows input pair order (i < j).
8. Coordinates must be integers.  Float policy: non-integer input is rejected up front; the
   canonical instance is integer-only, which keeps the Python and JS twins value-equal
   (Gate 0 found value DELTAs 1.75 vs 1 only on non-integer coordinates).

Usage (standard library only, run with python3 from anywhere):
  python3 examples/single_layer_edge_pair_check.py                  # every golden table, PASS/FAIL
  python3 examples/single_layer_edge_pair_check.py --show           # + full actual-vs-expected detail
  python3 examples/single_layer_edge_pair_check.py --impl my_impl.py # also check a learner file
  python3 examples/single_layer_edge_pair_check.py --vs-node         # + 0-DELTA parity vs the JS core
  python3 examples/single_layer_edge_pair_check.py --json            # pattern-scene lesson data (stdout)
  python3 examples/single_layer_edge_pair_check.py --json --data examples/ex_touching.json

Learner API (--impl): a file defining any of
  projects_overlap(a, b) -> bool                     (strict y-interval overlap)
  horiz_gap(a, b) -> int | None                      (None when the y-projections miss)
  match_space(shapes, min_space, layer="M1") -> list[dict]
where shapes are {"id", "layer", "x0", "y0", "x1", "y1"} dicts and min_space maps layer -> limit.
Missing functions are reported SKIP.  Anti-gaming: an implementation that returns memorized
answers fails the synthetic probes, the reversed-input checks and the limit sweep (none of
those inputs appear in the module texts); an implementation that mutates its input shapes
fails the input-integrity check; the quiz answers are recomputed from the implementation
itself, so a constant-returning match_space fails the quiz tables too.

--json emits EXACTLY the lesson-animator pattern-scene data shape (reference/storyboard.md,
"pattern" scene): chip, layers, colors, shapes, rules, markers, measurements.  rules is scoped
to min_space ONLY (Lab 03 owns space; min_width/min_enclosure stay out so the scene derives no
Lab 04+ markers and the engine's both-ways marker check passes).  measurements lists every
candidate pair (strict y-overlap) with its gap, passing or violating; pairs without y-overlap
are excluded (the engine cannot verify a null gap).

Exit code: 0 = no FAIL and no DELTA, 1 = any FAIL or DELTA.  SKIP never fails the run.
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # keep the read-only common/ tree free of __pycache__

HERE = Path(__file__).resolve().parent                      # examples/
MODULE = HERE.parent                                        # module01-03-single-layer-edge-pair
COURSE = MODULE.parent                                      # learn_pattern_matching
ROOT = COURSE.parent.parent                                 # clone root
DEFAULT_DATA = HERE / "tiny_patterns.json"
DEFAULT_CORE_JS = ROOT / "platform" / "assets" / "pattern-matching-core.js"
COMMON_DIR = COURSE / "common"
QUIZ_PATH = MODULE / "quiz.json"

LAYER_COLORS = {"M1": "#2a6f97", "M2": "#bc4749", "VIA": "#6a994e"}  # course core palette

# --------------------------------------------------------------------------------------
# Reference implementation (the exact rules of the docstring)
# --------------------------------------------------------------------------------------

def projects_overlap(a: dict, b: dict) -> bool:
    """Strict y-interval overlap: a.y0 < b.y1 and b.y0 < a.y1.  Y-touching is NOT overlap."""
    return a["y0"] < b["y1"] and b["y0"] < a["y1"]


def horiz_gap(a: dict, b: dict):
    """Gap between the facing vertical edges; None when the y-projections miss.

    b.x0 - a.x1 when a is left of b (a.x1 <= b.x0); the mirror when b is left of a;
    0 when x-touching or x-overlapping (touching VIOLATES: 0 < min_space).
    """
    if not projects_overlap(a, b):
        return None
    if a["x1"] <= b["x0"]:
        return b["x0"] - a["x1"]
    if b["x1"] <= a["x0"]:
        return a["x0"] - b["x1"]
    return 0


def match_space(shapes: list, min_space: dict, layer: str = "M1") -> list:
    """All space markers on `layer`, under the exact rules of the module docstring."""
    limit = min_space.get(layer)
    if limit is None:
        return []
    layer_shapes = [s for s in shapes if s["layer"] == layer]
    markers = []
    for i, a in enumerate(layer_shapes):
        for b in layer_shapes[i + 1:]:
            gap = horiz_gap(a, b)
            if gap is None or gap >= limit:
                continue
            left, right = (a, b) if a["x0"] <= b["x0"] else (b, a)
            markers.append({
                "type": "space",
                "layer": layer,
                "shapes": [left["id"], right["id"]],
                "value": gap,
                "limit": limit,
            })
    return markers


def validate_integer_coords(shapes: list) -> None:
    """Float policy: reject non-integer coordinates (rule 8)."""
    for s in shapes:
        for k in ("x0", "y0", "x1", "y1"):
            v = s[k]
            if isinstance(v, bool) or not isinstance(v, int):
                raise ValueError(f"shape {s.get('id')!r}: {k}={v!r} is not an integer")


def load_instance(path: Path) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_integer_coords(data["shapes"])
    return data


def by_id(data: dict, sid: str) -> dict:
    for s in data["shapes"]:
        if s["id"] == sid:
            return s
    raise KeyError(sid)


def S(sid, layer, x0, y0, x1, y1):
    return {"id": sid, "layer": layer, "x0": x0, "y0": y0, "x1": x1, "y1": y1}


def norm_markers(markers) -> list:
    """Canonical comparable form of a marker list (ordered)."""
    if not isinstance(markers, list):
        return [("NOT-A-LIST", type(markers).__name__)]
    out = []
    for m in markers:
        if not isinstance(m, dict):
            out.append(("NOT-A-DICT", repr(m)))
            continue
        out.append((
            m.get("type"), m.get("layer"), tuple(m.get("shapes") or []),
            m.get("value"), m.get("limit"),
        ))
    return out


# --------------------------------------------------------------------------------------
# Golden tables (expected values locked from the Gate 0 verified parity runs; every table
# is recomputed at runtime and compared against these constants)
# --------------------------------------------------------------------------------------

PROBE_RULES = {"M1": 2, "M2": 2}  # same limits as the canonical instance / JS core RULES

PROBES = {
    # x-touching (gap 0) with strict y-overlap -> touching VIOLATES (0 < 2)
    "p1_touching": [S("P", "M1", 0, 0, 5, 5), S("Q", "M1", 5, 1, 9, 4)],
    # y-touching only (Q.y0 == P.y1): strict overlap is FALSE -> not neighbors, no marker
    # (the x-gap would be 1 < 2 — this probe is what catches non-strict overlap)
    "p2_ytouch": [S("P", "M1", 0, 0, 5, 5), S("Q", "M1", 6, 5, 9, 9)],
    # gap exactly == limit -> passes (strict <)
    "p3_equal_limit": [S("E", "M1", 0, 0, 4, 3), S("F", "M1", 6, 0, 8, 3)],
    # reversed input order [R, L]: marker shapes must still be [left, right] by x0
    "p4_reversed": [S("R", "M1", 5, 1, 9, 3), S("L", "M1", 0, 1, 4, 3)],
    # three in a row: marker list order follows input pair order (i < j)
    "p5_multi_pair": [S("S1", "M1", 0, 0, 2, 2), S("S2", "M1", 3, 0, 5, 2), S("S3", "M1", 6, 0, 8, 2)],
    # cross-layer overlap (A on M1, C on M2): pairs never form across layers
    "p6_cross_layer": [S("A", "M1", 0, 0, 10, 10), S("C", "M2", 2, 2, 8, 8)],
    # layer with no min_space rule -> []
    "p7_no_rule": [S("P", "VIA", 0, 0, 5, 5), S("Q", "VIA", 5, 1, 9, 4)],
    # x-overlapping (not just touching) with y-overlap -> gap 0 -> violates
    "p8_x_overlap": [S("A", "M1", 0, 0, 10, 10), S("X", "M1", 5, 1, 7, 3)],
    # disjoint in y -> no facing edge pair
    "p9_disjoint_y": [S("A", "M1", 0, 0, 5, 5), S("Y", "M1", 6, 6, 9, 9)],
}

# Extra example instances (files in examples/), each flipping exactly one idea.
EXAMPLE_FILES = [
    "ex_touching.json",     # gap 0 (x-touching) VIOLATES
    "ex_ytouch.json",       # y-touching is NOT a neighbor (strict overlap)
    "ex_equal_limit.json",  # gap == limit PASSES (strict <)
    "ex_multi_pair.json",   # pair order (i<j) + [left,right] by x0
    "ex_cross_layer.json",  # layer filter first; no-rule layer skipped
    "ex_limit_flip.json",   # the min_space limit flips which pairs violate
]


def M(layer, shapes, value, limit):
    return {"type": "space", "layer": layer, "shapes": shapes, "value": value, "limit": limit}


def build_tables(canonical: dict, examples: dict) -> list:
    """Every match_space golden table: {id, title, why, shapes, rules, layer, expected}."""
    cshapes = canonical["shapes"]
    crules = canonical["rules"]["min_space"]
    rev = list(reversed(cshapes))
    ex = lambda name: examples[name]  # noqa: E731
    tables = [
        # --- canonical instance ---
        {"id": "canonical_m1", "title": "Canonical chip, layer M1",
         "why": "A-B gap 1 < min_space 2 violates; B-D gap 3 and A-D gap 8 pass",
         "shapes": cshapes, "rules": crules, "layer": "M1",
         "expected": [M("M1", ["A", "B"], 1, 2)]},
        {"id": "canonical_m2", "title": "Canonical chip, layer M2",
         "why": "only one M2 shape (C): no pairs exist",
         "shapes": cshapes, "rules": crules, "layer": "M2", "expected": []},
        {"id": "canonical_via", "title": "Canonical chip, layer VIA",
         "why": "VIA has no min_space rule: the layer is skipped",
         "shapes": cshapes, "rules": crules, "layer": "VIA", "expected": []},
        {"id": "canonical_m1_reversed", "title": "Canonical chip, M1, shapes reversed",
         "why": "reversed input must give the same single marker [A,B] (left/right by x0)",
         "shapes": rev, "rules": crules, "layer": "M1",
         "expected": [M("M1", ["A", "B"], 1, 2)]},
        # --- synthetic probes (inputs that appear in NO module text) ---
        {"id": "p1_touching", "title": "Probe: x-touching pair (gap 0)",
         "why": "horiz_gap returns 0 for x-touching; 0 < 2 -> touching VIOLATES",
         "shapes": PROBES["p1_touching"], "rules": PROBE_RULES, "layer": "M1",
         "expected": [M("M1", ["P", "Q"], 0, 2)]},
        {"id": "p2_ytouch", "title": "Probe: y-touching pair",
         "why": "Q.y0 == P.y1: strict y-overlap fails, so no marker even though the x-gap is 1",
         "shapes": PROBES["p2_ytouch"], "rules": PROBE_RULES, "layer": "M1", "expected": []},
        {"id": "p3_equal_limit", "title": "Probe: gap exactly at the limit",
         "why": "gap 2 == min_space 2 passes: the comparison is strict (<)",
         "shapes": PROBES["p3_equal_limit"], "rules": PROBE_RULES, "layer": "M1", "expected": []},
        {"id": "p4_reversed", "title": "Probe: reversed input [R, L]",
         "why": "marker shapes are ordered [left, right] by x0, not by input order",
         "shapes": PROBES["p4_reversed"], "rules": PROBE_RULES, "layer": "M1",
         "expected": [M("M1", ["L", "R"], 1, 2)]},
        {"id": "p5_multi_pair", "title": "Probe: three shapes, two violations",
         "why": "marker list order follows input pair order (i<j): (S1,S2) then (S2,S3)",
         "shapes": PROBES["p5_multi_pair"], "rules": PROBE_RULES, "layer": "M1",
         "expected": [M("M1", ["S1", "S2"], 1, 2), M("M1", ["S2", "S3"], 1, 2)]},
        {"id": "p6_cross_m1", "title": "Probe: cross-layer overlap, asked on M1",
         "why": "A (M1) and C (M2) overlap in x and y but pairs never form across layers",
         "shapes": PROBES["p6_cross_layer"], "rules": PROBE_RULES, "layer": "M1", "expected": []},
        {"id": "p6_cross_m2", "title": "Probe: cross-layer overlap, asked on M2",
         "why": "same pair from the M2 side: still no marker",
         "shapes": PROBES["p6_cross_layer"], "rules": PROBE_RULES, "layer": "M2", "expected": []},
        {"id": "p7_no_rule", "title": "Probe: layer without a min_space rule",
         "why": "VIA has no rule in min_space: match_space returns [] (layer skipped)",
         "shapes": PROBES["p7_no_rule"], "rules": PROBE_RULES, "layer": "VIA", "expected": []},
        {"id": "p8_x_overlap", "title": "Probe: x-overlapping pair",
         "why": "overlapping in x also gives gap 0 -> violates (0 < 2)",
         "shapes": PROBES["p8_x_overlap"], "rules": PROBE_RULES, "layer": "M1",
         "expected": [M("M1", ["A", "X"], 0, 2)]},
        {"id": "p9_disjoint_y", "title": "Probe: disjoint y-projections",
         "why": "no y-overlap -> no facing edge pair -> no marker",
         "shapes": PROBES["p9_disjoint_y"], "rules": PROBE_RULES, "layer": "M1", "expected": []},
        # --- extra example files ---
        {"id": "ex_touching_m1", "title": "ex_touching.json, M1",
         "why": "the two M1 shapes touch in x: gap 0 < 2 -> one marker with value 0",
         "shapes": ex("ex_touching.json")["shapes"],
         "rules": ex("ex_touching.json")["rules"]["min_space"], "layer": "M1",
         "expected": [M("M1", ["P", "Q"], 0, 2)]},
        {"id": "ex_ytouch_m1", "title": "ex_ytouch.json, M1",
         "why": "Q touches P only in y: not neighbors, no marker (x-gap 1 would violate)",
         "shapes": ex("ex_ytouch.json")["shapes"],
         "rules": ex("ex_ytouch.json")["rules"]["min_space"], "layer": "M1", "expected": []},
        {"id": "ex_equal_limit_m1", "title": "ex_equal_limit.json, M1",
         "why": "gap 2 == min_space 2: equality passes, no marker",
         "shapes": ex("ex_equal_limit.json")["shapes"],
         "rules": ex("ex_equal_limit.json")["rules"]["min_space"], "layer": "M1", "expected": []},
        {"id": "ex_multi_pair_m1", "title": "ex_multi_pair.json, M1",
         "why": "two violating pairs, produced in input pair order (i<j)",
         "shapes": ex("ex_multi_pair.json")["shapes"],
         "rules": ex("ex_multi_pair.json")["rules"]["min_space"], "layer": "M1",
         "expected": [M("M1", ["S1", "S2"], 1, 2), M("M1", ["S2", "S3"], 1, 2)]},
        {"id": "ex_cross_m1", "title": "ex_cross_layer.json, M1",
         "why": "A-B gap 4 passes; A-C is cross-layer and never paired",
         "shapes": ex("ex_cross_layer.json")["shapes"],
         "rules": ex("ex_cross_layer.json")["rules"]["min_space"], "layer": "M1", "expected": []},
        {"id": "ex_cross_m2", "title": "ex_cross_layer.json, M2",
         "why": "single M2 shape: no pairs",
         "shapes": ex("ex_cross_layer.json")["shapes"],
         "rules": ex("ex_cross_layer.json")["rules"]["min_space"], "layer": "M2", "expected": []},
        {"id": "ex_cross_via", "title": "ex_cross_layer.json, VIA",
         "why": "VIA has no min_space rule: skipped",
         "shapes": ex("ex_cross_layer.json")["shapes"],
         "rules": ex("ex_cross_layer.json")["rules"]["min_space"], "layer": "VIA", "expected": []},
        {"id": "ex_limit_flip_m1", "title": "ex_limit_flip.json, M1 (min_space 4)",
         "why": "limit 4 flips B-D (gap 3) to a violation: markers [A,B] value 1 and [B,D] value 3",
         "shapes": ex("ex_limit_flip.json")["shapes"],
         "rules": ex("ex_limit_flip.json")["rules"]["min_space"], "layer": "M1",
         "expected": [M("M1", ["A", "B"], 1, 4), M("M1", ["B", "D"], 3, 4)]},
    ]
    return tables


# Function-level tables for horiz_gap / projects_overlap (checked against --impl too).
def build_gap_tables(canonical: dict) -> list:
    A, B, D = (by_id(canonical, s) for s in ("A", "B", "D"))
    return [
        {"id": "gap_ab", "fn": "horiz_gap", "a": A, "b": B, "expected": 1,
         "why": "A.x1=10, B.x0=11, y-projections overlap -> gap 1"},
        {"id": "gap_ba", "fn": "horiz_gap", "a": B, "b": A, "expected": 1,
         "why": "horiz_gap is symmetric: same pair, arguments swapped -> still 1"},
        {"id": "gap_bd", "fn": "horiz_gap", "a": B, "b": D, "expected": 3,
         "why": "B.x1=15, D.x0=18 -> gap 3 (passes: 3 >= min_space 2)"},
        {"id": "gap_ad", "fn": "horiz_gap", "a": A, "b": D, "expected": 8,
         "why": "A.x1=10, D.x0=18 -> gap 8 (passes)"},
        {"id": "gap_touching", "fn": "horiz_gap", "a": PROBES["p1_touching"][0],
         "b": PROBES["p1_touching"][1], "expected": 0,
         "why": "x-touching (a.x1 == b.x0) returns 0, not None"},
        {"id": "gap_x_overlap", "fn": "horiz_gap", "a": PROBES["p8_x_overlap"][0],
         "b": PROBES["p8_x_overlap"][1], "expected": 0,
         "why": "x-overlapping also returns 0"},
        {"id": "gap_ytouch", "fn": "horiz_gap", "a": PROBES["p2_ytouch"][0],
         "b": PROBES["p2_ytouch"][1], "expected": None,
         "why": "y-touching only (b.y0 == a.y1): no strict overlap -> None"},
        {"id": "gap_disjoint_y", "fn": "horiz_gap", "a": PROBES["p9_disjoint_y"][0],
         "b": PROBES["p9_disjoint_y"][1], "expected": None,
         "why": "disjoint y-projections -> None (no facing edge pair)"},
    ]


def build_overlap_tables(canonical: dict) -> list:
    A, B = by_id(canonical, "A"), by_id(canonical, "B")
    return [
        {"id": "ov_ab", "a": A, "b": B, "expected": True,
         "why": "A and B overlap in y (2 < 5 and 2 < 6)"},
        {"id": "ov_ytouch", "a": PROBES["p2_ytouch"][0], "b": PROBES["p2_ytouch"][1],
         "expected": False, "why": "b.y0 == a.y1 is NOT strict overlap"},
        {"id": "ov_disjoint_y", "a": PROBES["p9_disjoint_y"][0], "b": PROBES["p9_disjoint_y"][1],
         "expected": False, "why": "disjoint y-intervals -> False"},
        {"id": "ov_x_touching", "a": PROBES["p1_touching"][0], "b": PROBES["p1_touching"][1],
         "expected": True, "why": "x-touching still has strict y-overlap -> True"},
    ]


# Limit sweep on the canonical M1 shapes (the min_space trade-off slider idea).
SWEEP_LIMITS = list(range(1, 11))
SWEEP_EXPECTED_COUNTS = [0, 1, 1, 2, 2, 2, 2, 2, 3, 3]  # gaps are 1 (A-B), 8 (A-D), 3 (B-D)


# --------------------------------------------------------------------------------------
# Quiz verification: every quiz answer is recomputed from the backend (reference or --impl)
# --------------------------------------------------------------------------------------

def quiz_specs() -> dict:
    """qid -> fn(ctx) -> the exact text of the correct choice, computed from the backend."""
    def q1(ctx):
        d = ctx["canonical"]
        return str(ctx["backend"].horiz_gap(by_id(d, "A"), by_id(d, "B")))

    def q2(ctx):
        return str(ctx["canonical"]["rules"]["min_space"]["M1"])

    def q3(ctx):
        d = ctx["canonical"]
        ms = ctx["backend"].match_space(d["shapes"], d["rules"]["min_space"], "M1")
        return str(len(ms))

    def q4(ctx):
        d = ctx["canonical"]
        return str(ctx["backend"].horiz_gap(by_id(d, "B"), by_id(d, "D")))

    def q5(ctx):
        d = ctx["examples"]["ex_touching.json"]
        ms = ctx["backend"].match_space(d["shapes"], d["rules"]["min_space"], "M1")
        if len(ms) != 1:
            return f"{len(ms)} markers (expected exactly one)"
        return f"One marker with value {ms[0]['value']}"

    def q6(ctx):
        d = ctx["examples"]["ex_ytouch.json"]
        ms = ctx["backend"].match_space(d["shapes"], d["rules"]["min_space"], "M1")
        return str(len(ms))

    def q7(ctx):
        d = ctx["examples"]["ex_equal_limit.json"]
        ms = ctx["backend"].match_space(d["shapes"], d["rules"]["min_space"], "M1")
        return str(len(ms))

    def q8(ctx):
        shapes = PROBES["p4_reversed"]
        ms = ctx["backend"].match_space(shapes, PROBE_RULES, "M1")
        got = tuple(ms[0]["shapes"]) if ms else None
        return {
            ("L", "R"): "L then R (left first by x0)",
            ("R", "L"): "R then L (input order)",
        }.get(got, "no marker")

    return {"q1": q1, "q2": q2, "q3": q3, "q4": q4, "q5": q5, "q6": q6, "q7": q7, "q8": q8}


# --------------------------------------------------------------------------------------
# Backends: the reference, or a learner --impl module
# --------------------------------------------------------------------------------------

class ReferenceBackend:
    name = "reference"
    projects_overlap = staticmethod(projects_overlap)
    horiz_gap = staticmethod(horiz_gap)
    match_space = staticmethod(match_space)


class ImplBackend:
    """Wraps a learner module; missing functions stay missing (reported SKIP)."""

    def __init__(self, module, path):
        self.name = f"impl:{Path(path).name}"
        self.projects_overlap = getattr(module, "projects_overlap", None)
        self.horiz_gap = getattr(module, "horiz_gap", None)
        self.match_space = getattr(module, "match_space", None)


def load_impl(path: Path):
    spec = importlib.util.spec_from_file_location("learner_impl_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# --------------------------------------------------------------------------------------
# Result collection and reporting
# --------------------------------------------------------------------------------------

class Results:
    def __init__(self, show: bool):
        self.show = show
        self.counts = {"PASS": 0, "FAIL": 0, "SKIP": 0, "DELTA": 0}
        self.failures = []

    def report(self, status: str, group: str, tid: str, title: str, detail: str = ""):
        self.counts[status] = self.counts.get(status, 0) + 1
        line = f"[{status}] {group}/{tid} — {title}"
        print(line)
        if self.show and detail:
            for ln in detail.rstrip().splitlines():
                print(f"         {ln}")
        if status in ("FAIL", "DELTA"):
            self.failures.append(f"{group}/{tid}: {title}")

    def summary(self) -> int:
        c = self.counts
        print(f"\nRESULT: {c['PASS']} PASS, {c['FAIL']} FAIL, {c['DELTA']} DELTA, {c['SKIP']} SKIP")
        if self.failures:
            print("Failures:")
            for f in self.failures:
                print(f"  - {f}")
        return 1 if (c["FAIL"] or c["DELTA"]) else 0


def pretty(obj) -> str:
    return json.dumps(obj, indent=2, default=str)


# --------------------------------------------------------------------------------------
# Table runners
# --------------------------------------------------------------------------------------

def run_match_tables(res: Results, tables: list, backend, impl_mode: bool):
    for t in tables:
        fn = backend.match_space
        if fn is None:
            res.report("SKIP", "match", t["id"], t["title"] + " (no match_space in impl)")
            continue
        shapes = copy.deepcopy(t["shapes"])
        snapshot = copy.deepcopy(shapes)
        try:
            got = fn(shapes, copy.deepcopy(t["rules"]), t["layer"])
        except Exception as e:  # learner code may raise; that is a FAIL, not a crash
            res.report("FAIL", "match", t["id"], t["title"], f"raised {type(e).__name__}: {e}")
            continue
        if impl_mode and shapes != snapshot:
            res.report("FAIL", "match", t["id"], t["title"] + " — impl MUTATED its input shapes")
            continue
        ok = norm_markers(got) == norm_markers(t["expected"])
        detail = ""
        if res.show or not ok:
            detail = f"expected: {pretty(t['expected'])}\nactual:   {pretty(got)}"
        res.report("PASS" if ok else "FAIL", "match", t["id"],
                   t["title"] + ("" if ok else f" — why: {t['why']}"), detail)


def run_gap_tables(res: Results, tables: list, backend, impl_mode: bool):
    for t in tables:
        fn = backend.horiz_gap
        if fn is None:
            res.report("SKIP", "gap", t["id"], "horiz_gap (no horiz_gap in impl)")
            continue
        a, b = copy.deepcopy(t["a"]), copy.deepcopy(t["b"])
        snap_a, snap_b = copy.deepcopy(a), copy.deepcopy(b)
        try:
            got = fn(a, b)
        except Exception as e:
            res.report("FAIL", "gap", t["id"], f"horiz_gap raised {type(e).__name__}: {e}")
            continue
        if impl_mode and (a != snap_a or b != snap_b):
            res.report("FAIL", "gap", t["id"], "horiz_gap MUTATED its input shapes")
            continue
        ok = got == t["expected"]
        detail = f"expected: {t['expected']!r}\nactual:   {got!r}\nwhy: {t['why']}"
        res.report("PASS" if ok else "FAIL", "gap", t["id"],
                   f"horiz_gap({t['a']['id']},{t['b']['id']}) = {t['expected']!r}",
                   detail if (res.show or not ok) else "")


def run_overlap_tables(res: Results, tables: list, backend, impl_mode: bool):
    for t in tables:
        fn = backend.projects_overlap
        if fn is None:
            res.report("SKIP", "overlap", t["id"], "projects_overlap (not in impl)")
            continue
        a, b = copy.deepcopy(t["a"]), copy.deepcopy(t["b"])
        snap_a, snap_b = copy.deepcopy(a), copy.deepcopy(b)
        try:
            got = fn(a, b)
        except Exception as e:
            res.report("FAIL", "overlap", t["id"], f"projects_overlap raised {type(e).__name__}: {e}")
            continue
        if impl_mode and (a != snap_a or b != snap_b):
            res.report("FAIL", "overlap", t["id"], "projects_overlap MUTATED its input shapes")
            continue
        ok = bool(got) == t["expected"]
        detail = f"expected: {t['expected']}\nactual:   {got!r}\nwhy: {t['why']}"
        res.report("PASS" if ok else "FAIL", "overlap", t["id"],
                   f"projects_overlap({t['a']['id']},{t['b']['id']}) = {t['expected']}",
                   detail if (res.show or not ok) else "")


def run_sweep(res: Results, canonical: dict, backend, impl_mode: bool):
    fn = backend.match_space
    if fn is None:
        res.report("SKIP", "sweep", "limit_sweep", "no match_space in impl")
        return
    m1_shapes = [s for s in canonical["shapes"] if s["layer"] == "M1"]
    bad = []
    rows = []
    for limit, expected_count in zip(SWEEP_LIMITS, SWEEP_EXPECTED_COUNTS):
        got = fn(copy.deepcopy(m1_shapes), {"M1": limit}, "M1")
        n = len(got) if isinstance(got, list) else -1
        rows.append(f"min_space={limit}: {n} marker(s) (expected {expected_count})")
        if n != expected_count:
            bad.append(limit)
    ok = not bad
    detail = "\n".join(rows)
    res.report("PASS" if ok else "FAIL", "sweep", "limit_sweep",
               "min_space trade-off on canonical M1 shapes (limits 1..10)"
               + ("" if ok else f" — wrong at limits {bad}"),
               detail if (res.show or not ok) else "")


def run_quiz(res: Results, ctx: dict, backend, impl_mode: bool):
    if not QUIZ_PATH.exists():
        res.report("SKIP", "quiz", "quiz_json", "quiz.json not found")
        return
    quiz = json.loads(QUIZ_PATH.read_text(encoding="utf-8"))
    specs = quiz_specs()
    for q in quiz.get("questions", []):
        qid = q.get("id")
        spec = specs.get(qid)
        if spec is None:
            res.report("SKIP", "quiz", qid, "no checker spec for this question")
            continue
        try:
            expected_text = spec(ctx)
        except Exception as e:
            res.report("FAIL", "quiz", qid, f"spec raised {type(e).__name__}: {e}")
            continue
        choices = q.get("choices") or []
        answer = q.get("answer")
        ok = isinstance(answer, int) and 0 <= answer < len(choices) and choices[answer] == expected_text
        detail = (f"choices[answer={answer}]: {choices[answer] if isinstance(answer, int) and 0 <= answer < len(choices) else answer!r}\n"
                  f"recomputed:  {expected_text}")
        res.report("PASS" if ok else "FAIL", "quiz", qid,
                   f"quiz answer recomputed from the {'impl' if impl_mode else 'reference'}",
                   detail if (res.show or not ok) else "")


# --------------------------------------------------------------------------------------
# common/ cross-check (read-only import): the reference must agree with the course twin
# --------------------------------------------------------------------------------------

def run_common_parity(res: Results, canonical: dict):
    try:
        sys.path.insert(0, str(COMMON_DIR))
        import patternutil  # noqa: F401
        import solvers
    except Exception as e:
        res.report("SKIP", "common", "import", f"common/ not importable ({type(e).__name__}: {e})")
        return
    finally:
        if str(COMMON_DIR) in sys.path:
            sys.path.remove(str(COMMON_DIR))

    def common_match(shapes, rules, layer):
        data = {"shapes": copy.deepcopy(shapes), "rules": {"min_space": copy.deepcopy(rules)}}
        return solvers.match_space(data, layer)

    cases = [("canonical_m1", canonical["shapes"], canonical["rules"]["min_space"], "M1"),
             ("canonical_m2", canonical["shapes"], canonical["rules"]["min_space"], "M2"),
             ("canonical_via", canonical["shapes"], canonical["rules"]["min_space"], "VIA")]
    for name, shapes in PROBES.items():
        cases.append((name, shapes, PROBE_RULES, "M1"))
    cases.append(("p6_cross_m2", PROBES["p6_cross_layer"], PROBE_RULES, "M2"))
    cases.append(("p7_no_rule_via", PROBES["p7_no_rule"], PROBE_RULES, "VIA"))

    for cid, shapes, rules, layer in cases:
        ref = match_space(copy.deepcopy(shapes), rules, layer)
        try:
            com = common_match(shapes, rules, layer)
        except Exception as e:
            res.report("FAIL", "common", cid, f"common solvers.match_space raised {type(e).__name__}: {e}")
            continue
        ok = norm_markers(ref) == norm_markers(com)
        res.report("PASS" if ok else "FAIL", "common", cid,
                   f"reference == common/solvers.py match_space ({layer})",
                   f"reference: {pretty(ref)}\ncommon:    {pretty(com)}" if (res.show or not ok) else "")

    for t in build_gap_tables(canonical):
        ref = horiz_gap(t["a"], t["b"])
        com = patternutil.horiz_gap(t["a"], t["b"])
        ok = ref == com
        res.report("PASS" if ok else "FAIL", "common", "gap_" + t["id"],
                   f"reference == common/patternutil.py horiz_gap ({t['a']['id']},{t['b']['id']})",
                   f"reference: {ref!r}\ncommon:    {com!r}" if (res.show or not ok) else "")

    for t in build_overlap_tables(canonical):
        ref = projects_overlap(t["a"], t["b"])
        com = patternutil.projects_overlap_x(t["a"], t["b"])
        ok = ref == com
        res.report("PASS" if ok else "FAIL", "common", "ov_" + t["id"],
                   f"reference == common/patternutil.py projects_overlap_x ({t['a']['id']},{t['b']['id']})",
                   f"reference: {ref}\ncommon:    {com}" if (res.show or not ok) else "")


# --------------------------------------------------------------------------------------
# --vs-node: 0-DELTA parity against the browser lab's JS core
# --------------------------------------------------------------------------------------

NODE_PROBE_MJS = """\
import fs from "node:fs";
import { pathToFileURL } from "node:url";
const [corePath, probesPath, outPath] = process.argv.slice(2);
const core = await import(pathToFileURL(corePath).href);
const probes = JSON.parse(fs.readFileSync(probesPath, "utf8"));
const results = {};
for (const [name, p] of Object.entries(probes)) results[name] = core.matchSpace(p.shapes, p.layer);
fs.writeFileSync(outPath, JSON.stringify({ starter: core.STARTER, rules: core.RULES, chip: core.CHIP, results }));
"""


def run_vs_node(res: Results, canonical: dict, core_js: Path):
    node = shutil.which("node")
    if node is None:
        res.report("SKIP", "vs-node", "node", "node not found on PATH")
        return
    if not core_js.exists():
        res.report("SKIP", "vs-node", "core", f"JS core not found: {core_js}")
        return

    cshapes = canonical["shapes"]
    probes = {
        "canonical_m1": {"shapes": cshapes, "layer": "M1"},
        "canonical_m2": {"shapes": cshapes, "layer": "M2"},
        "canonical_via": {"shapes": cshapes, "layer": "VIA"},
        "canonical_m1_reversed": {"shapes": list(reversed(cshapes)), "layer": "M1"},
    }
    for name, shapes in PROBES.items():
        probes[name] = {"shapes": shapes, "layer": "M1"}
    probes["p6_cross_m2"] = {"shapes": PROBES["p6_cross_layer"], "layer": "M2"}
    probes["p7_no_rule_via"] = {"shapes": PROBES["p7_no_rule"], "layer": "VIA"}

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / "probe.mjs").write_text(NODE_PROBE_MJS, encoding="utf-8")
        (td / "probes.json").write_text(json.dumps(probes), encoding="utf-8")
        proc = subprocess.run(
            [node, str(td / "probe.mjs"), str(core_js), str(td / "probes.json"), str(td / "out.json")],
            capture_output=True, text=True, timeout=120)
        if proc.returncode != 0 or not (td / "out.json").exists():
            res.report("FAIL", "vs-node", "probe", "node probe failed",
                       (proc.stdout + proc.stderr).strip()[:2000])
            return
        out = json.loads((td / "out.json").read_text(encoding="utf-8"))

    # 1) hardcoded-copy check: the JS core's STARTER/RULES/CHIP must equal tiny_patterns.json
    js_shapes, js_rules, js_chip = out["starter"], out["rules"], out["chip"]
    shape_diffs = []
    if [s["id"] for s in js_shapes] != [s["id"] for s in cshapes]:
        shape_diffs.append(f"input order: JS {[s['id'] for s in js_shapes]} vs JSON {[s['id'] for s in cshapes]}")
    for js_s in js_shapes:
        j = next((s for s in cshapes if s["id"] == js_s["id"]), None)
        if j is None:
            shape_diffs.append(f"{js_s['id']}: missing in JSON")
            continue
        for k in ("layer", "x0", "y0", "x1", "y1"):
            if js_s[k] != j[k]:
                shape_diffs.append(f"{js_s['id']}.{k}: JS {js_s[k]!r} vs JSON {j[k]!r}")
    ok = not shape_diffs
    res.report("PASS" if ok else "FAIL", "vs-node", "hardcoded_shapes",
               "JS core STARTER == tiny_patterns.json shapes (incl. input order)",
               "\n".join(shape_diffs) if (res.show or not ok) else "")

    rule_diffs = []
    for section in sorted(set(js_rules) | set(canonical["rules"])):
        a, b = js_rules.get(section, {}), canonical["rules"].get(section, {})
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k):
                rule_diffs.append(f"{section}.{k}: JS {a.get(k)!r} vs JSON {b.get(k)!r}")
    ok = not rule_diffs
    res.report("PASS" if ok else "FAIL", "vs-node", "hardcoded_rules",
               "JS core RULES == tiny_patterns.json rules",
               "\n".join(rule_diffs) if (res.show or not ok) else "")

    chip_diffs = [f"{k}: JS {js_chip.get(k)!r} vs JSON {canonical['chip'].get(k)!r}"
                  for k in ("x0", "y0", "x1", "y1") if js_chip.get(k) != canonical["chip"].get(k)]
    ok = not chip_diffs
    res.report("PASS" if ok else "FAIL", "vs-node", "hardcoded_chip",
               "JS core CHIP == tiny_patterns.json chip",
               "\n".join(chip_diffs) if (res.show or not ok) else "")

    # 2) match-output parity: JS matchSpace vs the Python reference, ordered deep-diff.
    #    Canonical probes use the JSON rules; synthetic probes use the JS-dumped rules
    #    (the JS core cannot inject rules — the hardcoded_rules check above binds the two).
    js_ms_rules = (out["rules"].get("min_space") or {})
    deltas = 0
    for name, p in probes.items():
        rules = canonical["rules"]["min_space"] if name.startswith("canonical") else js_ms_rules
        py = match_space(copy.deepcopy(p["shapes"]), rules, p["layer"])
        js = out["results"].get(name)
        ok = norm_markers(py) == norm_markers(js)
        if not ok:
            deltas += 1
        res.report("PASS" if ok else "DELTA", "vs-node", name,
                   f"JS matchSpace == Python reference ({p['layer']})",
                   f"python: {pretty(py)}\njs:     {pretty(js)}" if (res.show or not ok) else "")
    print(f"vs-node: {len(probes)} match probe(s), {deltas} DELTA (integer-coordinate scope; "
          f"float coordinates are rejected by rule 8)")


# --------------------------------------------------------------------------------------
# --json: the lesson-animator pattern-scene data shape (EXACTLY chip/layers/colors/shapes/
# rules/markers/measurements; rules scoped to min_space only — see module docstring)
# --------------------------------------------------------------------------------------

def pattern_scene_json(instance: dict) -> dict:
    shapes = instance["shapes"]
    validate_integer_coords(shapes)
    min_space = instance["rules"].get("min_space", {})
    markers, measurements = [], []
    for layer, limit in min_space.items():  # JSON key order (M1, M2)
        layer_shapes = [s for s in shapes if s["layer"] == layer]
        for i, a in enumerate(layer_shapes):
            for b in layer_shapes[i + 1:]:
                gap = horiz_gap(a, b)
                if gap is None:
                    continue  # no facing edge pair: the engine cannot verify a null gap
                left, right = (a, b) if a["x0"] <= b["x0"] else (b, a)
                measurements.append({"type": "space", "shapes": [left["id"], right["id"]],
                                     "value": gap, "limit": limit})
                if gap < limit:
                    markers.append({"type": "space", "layer": layer,
                                    "shapes": [left["id"], right["id"]],
                                    "value": gap, "limit": limit})
    return {
        "chip": instance["chip"],
        "layers": instance.get("layers") or sorted({s["layer"] for s in shapes}),
        "colors": LAYER_COLORS,
        "shapes": shapes,
        "rules": {"min_space": min_space},
        "markers": markers,
        "measurements": measurements,
    }


# --------------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------------

def resolve_path(arg: str) -> Path:
    """Resolve a user-given path: as given (CWD/absolute), then relative to examples/, then to the module dir."""
    p = Path(arg)
    if p.is_absolute() or p.exists():
        return p
    for base in (HERE, MODULE):
        alt = base / arg
        if alt.exists():
            return alt
    return p


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--show", action="store_true", help="print full actual-vs-expected detail")
    ap.add_argument("--impl", metavar="FILE", help="also check a learner implementation file")
    ap.add_argument("--vs-node", action="store_true", help="also diff against the JS core (0 DELTA)")
    ap.add_argument("--json", action="store_true", help="emit the pattern-scene lesson data (stdout)")
    ap.add_argument("--data", metavar="FILE", help="instance file (default: examples/tiny_patterns.json)")
    ap.add_argument("--core-js", metavar="FILE", default=str(DEFAULT_CORE_JS),
                    help="path to pattern-matching-core.js for --vs-node")
    args = ap.parse_args()

    data_path = resolve_path(args.data) if args.data else DEFAULT_DATA
    try:
        canonical = load_instance(data_path)
    except (ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"FAIL: {data_path}: {e}")
        print("(rule 8: coordinates must be integers — the float policy rejects non-integer input)")
        return 1

    examples = {}
    for name in EXAMPLE_FILES:
        p = HERE / name
        if p.exists():
            try:
                examples[name] = load_instance(p)
            except (ValueError, KeyError, json.JSONDecodeError) as e:
                print(f"FAIL: {p}: {e}")
                return 1

    if args.json:
        print(json.dumps(pattern_scene_json(canonical), indent=2))
        return 0

    res = Results(show=args.show)
    backend = ReferenceBackend()
    impl_mode = False
    if args.impl:
        impl_path = resolve_path(args.impl)
        if not impl_path.exists():
            print(f"FAIL: --impl file not found: {impl_path}")
            return 1
        try:
            module = load_impl(impl_path)
        except Exception as e:
            print(f"FAIL: cannot import --impl {impl_path}: {type(e).__name__}: {e}")
            return 1
        backend = ImplBackend(module, impl_path)
        impl_mode = True
        print(f"Checking implementation: {impl_path}\n")

    tables = build_tables(canonical, examples)
    run_match_tables(res, tables, backend, impl_mode)
    run_gap_tables(res, build_gap_tables(canonical), backend, impl_mode)
    run_overlap_tables(res, build_overlap_tables(canonical), backend, impl_mode)
    run_sweep(res, canonical, backend, impl_mode)

    ctx = {"canonical": canonical, "examples": examples, "backend": backend}
    run_quiz(res, ctx, backend, impl_mode)

    if not impl_mode:
        run_common_parity(res, canonical)
    if args.vs_node:
        run_vs_node(res, canonical, Path(args.core_js))

    return res.summary()


if __name__ == "__main__":
    sys.exit(main())
