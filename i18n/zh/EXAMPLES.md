# 示例 — Lab 03：单层边对（间距）

**目标。** 给定命名层上的矩形和每层的 `min_space` 规则，找出所有**同层邻居图形**中相对的竖直边距离小于限制的每一对，
并为每个违规对产生一个**间距标记**。在标准芯片上（`examples/tiny_patterns.json`，实验 02 中引入——正如你在实验 02 中所见，
每个矩形都有四条边）答案恰好是**一个**标记：`{A, B}`，间距 **1**，限制 **2**。

以下所有内容都由检查器产生；你自己运行：

```bash
python3 examples/single_layer_edge_pair_check.py --show        # 每个表，带完整细节
python3 examples/single_layer_edge_pair_check.py --vs-node     # + 与 JS 核心 0-DELTA 一致性
```

## API（要实现什么）

```python
def projects_overlap(a, b) -> bool:
    """严格的 y 区间重叠：a['y0'] < b['y1'] and b['y0'] < a['y1']。
    Y 相接（b['y0'] == a['y1']）不是重叠。"""

def horiz_gap(a, b) -> int | None:
    """相对的竖直边之间的间距；y 投影错开时为 None。
    a 在 b 左边时为 b.x0 - a.x1（a.x1 <= b.x0）；否则取镜像；
    x 相接或 x 重叠时为 0。"""

def match_space(shapes, min_space, layer="M1") -> list[dict]:
    """`layer` 上所有间距标记（见下面的确切规则）。"""
```

图形是 `{"id", "layer", "x0", "y0", "x1", "y1"}` 字典（整数坐标——检查器拒绝非整数输入）。`min_space` 把层名映射到限制，
例如 `{"M1": 2, "M2": 2}`。用 `python3 examples/single_layer_edge_pair_check.py --impl my_impl.py` 检查你的文件；
缺失的函数会报告为 `SKIP`。

## 确切规则

1. **层过滤先行。** 只有 `layer ==` 所请求层的图形才会被配对；跨层对永远不组成。没有 `min_space` 规则的层产生 `[]`（跳过）。
2. **对的顺序。** 对按输入顺序迭代（`i < j`），在该层的图形中按输入顺序。
3. **候选对。** y 投影必须**严格**重叠：`a.y0 < b.y1 and b.y0 < a.y1`。Y 相接不是重叠，所以 y 相接的图形**不是邻居**。
4. **间距。** 没有 y 重叠时 `horiz_gap` 返回 `None`；a 在 b 左边时（`a.x1 <= b.x0`）为 `b.x0 - a.x1`；否则取镜像；
   **x 相接或 x 重叠时为 0**。
5. **判定。** 只有当 `gap < min_space[layer]` 时才产生标记——**严格**：间距恰好等于限制时**通过**。由于相接给出间距 0
   且 `0 < limit`，**相接违反**。
6. **标记图形。** 按 `x0` 排序为 `[左, 右]`（平局：输入顺序），与输入顺序无关。
7. **标记模式。** `{"type": "space", "layer": layer, "shapes": [left, right], "value": gap, "limit": min_space[layer]}`；
   标记**列表**跟随输入对顺序（`i < j`）。

## 伪代码

```text
match_space(shapes, min_space, layer):
    limit = min_space[layer]                      # 该层没有规则 -> []
    if limit is missing: return []
    layer_shapes = shapes on `layer`, in input order
    markers = []
    for i, a in enumerate(layer_shapes):
        for b in layer_shapes[i+1:]:              # 输入对顺序 (i < j)
            if not (a.y0 < b.y1 and b.y0 < a.y1): # 严格 y 重叠；y 相接被排除
                continue
            gap = b.x0 - a.x1  if a.x1 <= b.x0
                else a.x0 - b.x1  if b.x1 <= a.x0
                else 0                            # x 相接 / x 重叠 -> 0（违规）
            if gap < limit:                        # 严格：gap == limit 通过
                left, right = by x0 (tie: input order)
                markers.append({type: "space", layer, shapes: [left, right],
                                value: gap, limit: limit})
    return markers
```

## 基准表（从 `python3 examples/single_layer_edge_pair_check.py --show` 粘贴）

标准芯片（`tiny_patterns.json`）：A M1 (2,2)-(10,6) · B M1 (11,2)-(15,5) · D M1 (18,2)-(19,8) ·
C M2 (4,8)-(14,12) · V VIA (5,3)-(7,5)；`min_space` {M1: 2, M2: 2}。

| 对（M1） | y 重叠 | 间距 | 限制 | 判定 | 原因 |
|---|---|---|---|---|---|
| A–B | 严格是 | 1 | 2 | **标记** 值 1 | 1 < 2（检查器 `gap/gap_ab`、`match/canonical_m1`） |
| A–D | 严格是 | 8 | 2 | 通过 | 8 ≥ 2（`gap/gap_ad`） |
| B–D | 严格是 | 3 | 2 | 通过 | 3 ≥ 2（`gap/gap_bd`） |

| 表 | 预期 | 原因 |
|---|---|---|
| `match/canonical_m1` | 恰好 1 个标记 `{type: space, layer: M1, shapes: [A, B], value: 1, limit: 2}` | 只有 A–B 违规 |
| `match/canonical_m2` | `[]` | 一个 M2 图形（C）：没有对 |
| `match/canonical_via` | `[]` | VIA 没有 `min_space` 规则：跳过 |
| `match/canonical_m1_reversed` | 同一个标记 `[A, B]` | 反转输入什么都不改变（按 x0 的 [左, 右]） |
| `match/p1_touching` | 1 个标记 `[P, Q]` 值 **0** 限制 2 | x 相接 → 间距 0 → 0 < 2 违规 |
| `match/p2_ytouch` | `[]` | y 相接（Q.y0 == P.y1）不是严格重叠；间距 1 从未测量 |
| `match/p3_equal_limit` | `[]` | 间距 2 == 限制 2 通过（严格 `<`） |
| `match/p4_reversed` | 1 个标记 `[L, R]` 值 1 | 输入顺序 [R, L] 仍产生 [左, 右] |
| `match/p5_multi_pair` | 2 个标记 `[S1,S2]` v1 然后 `[S2,S3]` v1 | 列表顺序 = 输入对顺序 (i<j) |
| `match/p6_cross_m1` / `p6_cross_m2` | `[]` / `[]` | 重叠的 A（M1）× C（M2）跨层永远不配对 |
| `match/p7_no_rule` | `[]` | 没有规则的层被跳过 |
| `match/p8_x_overlap` | 1 个标记 `[A, X]` 值 0 | x 重叠也给出间距 0 → 违规 |
| `match/p9_disjoint_y` | `[]` | y 投影不相交 → 没有相对边对 |

额外的示例文件（每个恰好翻转一个想法；都在 `examples/` 中）：

| 文件 | 想法 | 检查器结果（M1） |
|---|---|---|
| `ex_touching.json` | 相接违反 | 1 个标记 `[P,Q]` 值 0 限制 2 |
| `ex_ytouch.json` | y 相接不是邻居 | `[]`（间距 1 本会违规） |
| `ex_equal_limit.json` | 相等通过 | `[]`（间距 2 == 限制 2） |
| `ex_multi_pair.json` | 对顺序 + [左, 右] | 2 个标记 `[S1,S2]` v1、`[S2,S3]` v1 |
| `ex_cross_layer.json` | 层过滤先行 | M1 `[]`（A–B 间距 4 通过），M2 `[]`，VIA `[]`（无规则） |
| `ex_limit_flip.json` | 限制翻转判定 | min_space 4 → 2 个标记 `[A,B]` v1、`[B,D]` v3 |

min_space 权衡（滑块的想法），标准 M1 图形，来自 `sweep/limit_sweep`：

| min_space | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 标记 | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 3 | 3 |

（间距是 1、8、3：一对恰好当它的间距 < 限制时违规。）

## 试试这些

```bash
# 带完整细节的全部自检
python3 examples/single_layer_edge_pair_check.py --show

# 检查你自己的实现（SKIP = 函数尚未编写）
python3 examples/single_layer_edge_pair_check.py --impl my_impl.py

# 与浏览器实验的 JavaScript 核心 0-DELTA 一致性（需要 node）
python3 examples/single_layer_edge_pair_check.py --vs-node

# lesson-animator pattern 场景的数据文件（Stage 5b --data 输入）
python3 examples/single_layer_edge_pair_check.py --json > /tmp/pattern-data.json
python3 examples/single_layer_edge_pair_check.py --json --data examples/ex_touching.json

# 证明这些表会咬人：每个 wrong/ 文件都必须 FAIL（退出码 1）
python3 examples/single_layer_edge_pair_check.py --impl examples/wrong/wrong_ytouch_counts.py
python3 examples/single_layer_edge_pair_check.py --impl examples/wrong/wrong_constant_answer.py
```

`examples/wrong/` 画廊——每个文件恰好破坏一条规则，检查器会抓住它：

| 错误文件 | 缺陷 | 抓住它的 |
|---|---|---|
| `wrong_ytouch_counts.py` | 非严格 y 重叠 (`<=`) | `p2_ytouch`、`ex_ytouch_m1`、`gap_ytouch`、`ov_ytouch`、测验 q6 |
| `wrong_touching_passes.py` | 跳过间距 0 的对 | `p1_touching`、`p8_x_overlap`、`ex_touching_m1`、测验 q5 |
| `wrong_equal_fails.py` | `gap <= limit` 产生 | `p3_equal_limit`、`ex_equal_limit_m1`、`limit_sweep`、测验 q7 |
| `wrong_input_order.py` | 图形按输入顺序 | `p4_reversed`、`canonical_m1_reversed`、测验 q8 |
| `wrong_cross_layer.py` | 没有层过滤 | `canonical_m1`/`canonical_m2`（多余的 A–V 标记）、`p6_cross_*`、`ex_cross_*`、测验 q3 |
| `wrong_constant_answer.py` | 死记基准，输入被忽略 | 20 个 match 表 + `limit_sweep` + 测验 q5–q8 |

## starters 提示（问 *为什么*）

- 用一句话解释为什么 B–D（间距 3）不产生标记而 A–B（间距 1）产生。
- 为什么 `ex_ytouch.json` 不产生标记，即使它的 x 间距是 1？
- 为什么相接（间距 0）违反，而间距恰好等于限制时通过？
- 当输入图形反转时，标记列表有什么变化——什么不变？
- 在 `ex_limit_flip.json` 上，min_space 为 2、4 和 9 时哪些对违规？为什么？

## 下一个实验

间距规则比较**两个**图形。但一个图形也能自己违反规则——多薄才算太薄？
实验 04 测量每个区域的最小跨度。
