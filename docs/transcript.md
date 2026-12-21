# Single-layer edge-pair (space)

**Module id:** module01-03-single-layer-edge-pair
**Lab:** single-layer-edge-pair
**Tracks:** A (implement) · B (browser lab)

## Slide 1 — How close is too close?

How close is too close? That is the question this lab answers. Lab 02 gave you every edge of every shape. Now we compare the facing edges of two shapes. One breaking pair can fail a whole chip. By the end, you will measure gaps and read markers yourself.

## Slide 2 — The chip from Lab 02

This is the same chip as in Lab 02. Five rectangles sit on three layers. A, B and D sit on M1, C sits on M2, and V is a via. Each layer keeps its own colour, so the layers are easy to tell apart. We will compare the shapes on M1, two at a time.

## Slide 3 — The space rule

Shapes on the same layer must keep their distance. The rule is called min space. It sets a minimum gap for each layer. On M1, the minimum space is two. On M2, it is also two. A pair that comes closer breaks the rule.

## Slide 4 — Facing edges

Look at A and B on M1. They sit side by side. The right edge of A faces the left edge of B. These are the facing edges of the pair. The distance between them is called the gap. That gap is what we measure.

## Slide 5 — Pause and guess

A ends at ten. B starts at eleven. The gap is small, but how small? Pause and guess: is the gap smaller than two, or larger?

## Slide 6 — Smaller: the gap is one

Smaller. The gap between A and B is one. But before we judge any pair, we must ask who counts as a neighbor. Two conditions decide whether a pair exists at all. We will take the two conditions one at a time.

## Slide 7 — Same layer first

The first condition is the layer. Both shapes must sit on the same layer. C sits on M2, so C never pairs with A or B. Pairs only form inside one layer. The layer filter comes first, before any measuring.

## Slide 8 — Shared height

The second condition is height. Drop a shadow straight down from each shape. The two shadows must share some height. A covers heights two to six. B covers heights two to five. Their shadows share the band from two to five, called the projection overlap.

## Slide 9 — Touching heights do not count

Touching is not sharing. If one shape ended exactly where the other began, the shadows would only touch. Such a pair is not a neighbor pair. There is no shared height, so there is no gap to measure.

## Slide 10 — Measuring the gap

The gap is a horizontal distance. Take the left edge of B and subtract the right edge of A. Eleven minus ten gives one. That difference is the gap between A and B. The same subtraction works for any facing pair. If B sat left of A, we would subtract the other way.

## Slide 11 — Pause and guess

Now look at B and D on M1. They also sit side by side. Their heights overlap too. Pause and guess: is the gap between B and D smaller than two?

## Slide 12 — No: the gap is three

No. The gap between B and D is three. B ends at fifteen, and D starts at eighteen. Three is more than two, so this pair passes. D sits further right than B, so its gaps are wider. The gap between A and D is eight. That pair passes as well.

## Slide 13 — The comparison

Here is the comparison that decides everything. A pair breaks the rule only when its gap is smaller than the limit. If the gap is larger, the pair passes. The limit comes from the layer of the pair.

## Slide 14 — Passing pairs leave nothing

A pair that passes leaves nothing behind. No marker and no record. Only a breaking pair produces a marker. So most pairs are quickly forgotten.

## Slide 15 — The marker

When a pair breaks the rule, the matcher records a marker. The marker names the layer of the pair. It names the two shapes, with the left shape first. It records the gap it measured. It records the limit that was broken.

## Slide 16 — One marker on this chip

Pairs are checked in the order the shapes are listed. On our chip, exactly one pair breaks the rule. So exactly one marker appears. It names A and B, with gap one and limit two. That single marker is the result our checker expects.

## Slide 17 — Pause and guess

The via V sits on the same chip as A. Think about the layer of each shape. Pause and guess: does the pair A and V get checked?

## Slide 18 — No: different layers never pair

No. V sits on the via layer, and A sits on M1. Different layers never pair. The via layer has no space rule at all. A layer without a rule is skipped entirely.

## Slide 19 — Trap one: touching

Now three traps, and the first is touching. Two shapes can touch exactly, edge to edge. Touching is the closest they can get. Their gap is zero. Zero is less than two, so touching breaks the rule. A touching pair gets a marker with gap zero.

## Slide 20 — Trap two: equality

The second trap is equality. A gap exactly equal to the limit passes. The comparison is strict. Only a smaller gap breaks the rule. A gap of two against a limit of two passes.

## Slide 21 — Trap three: the wrong edges

The third trap is measuring the wrong edges. The gap runs between the facing vertical edges. Not between the corners, and not diagonally. Corner distances would give the wrong answer.

## Slide 22 — The trade-off

The limit is a trade-off. Raise it, and more pairs break. At a limit of four, A and B still break. B and D now break too, because three is under four. That makes two markers. Lower it, and some pairs start passing again.

## Slide 23 — Pause and guess

Think about all three gaps on M1. Pause and guess: at a limit of nine, how many markers does M1 get?

## Slide 24 — Three markers

Three. The gaps on M1 are one, three and eight. All three are under nine, so all three pairs break. Lower the limit to one instead, and no pair breaks at all. The limit decides how strict the check is.

## Slide 25 — Your turn: the browser lab

Your turn in the browser lab. Pick two facing edges and read the gap. The verdict badge tells you pass or violation. The measurement appears as soon as the pair is complete. Try A and B first, then B and D.

## Slide 26 — Your turn: the slider and the table

Drag the limit slider and watch the markers flip. The trace table lists every candidate pair, one per row. Each row shows the gap, the limit, and the verdict.

## Slide 27 — Your turn: the Python track

On the Python track, call the match space function on layer M1. Check that exactly one marker comes back. It should name A and B, with gap one and limit two. The checker recomputes every answer from the shapes. The same rules apply in both tracks. Then try the touching example and expect a marker with gap zero.

## Slide 28 — Remember

Remember. Neighbors share a layer and a band of height. Touching heights do not count. The gap is measured between facing edges. A marker appears only when the gap is under the limit. Touching shapes break the rule, and equality passes.

## Slide 29 — What comes next

Space rules compare two shapes. But a single shape can break a rule all by itself. How thin is too thin? Lab 04 measures each region's smallest extent.
