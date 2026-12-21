"""Chinese text for the Lab 03 browser lab (single-layer edge-pair, space), except the lab's own strings module.

Every word of the lab's own UI lives in platform/tools/single-layer-edge-pair/single-layer-edge-pair-strings.js,
which carries its English, French and Chinese copies in ONE file (STRINGS.en / STRINGS.fr / STRINGS.zh, same shape —
checked on every build by tools/strings_shape.mjs). build_site.py injects the site-owned Chinese copy
(i18n/zh/lab_strings_zh.json) into every built copy and patches DEFAULT_LANG to the page's language, so no second
strings file can drift.

What is left here are exact (file, English snippet, Chinese text) replacements for:
  - the lab page (index.html): lang attribute, title, skip link, eyebrow, h1, lead;
  - the shared challenge chrome (assets/clustering-ui.js): status texts, buttons, headings, progress word;
  - the model's challenge level names (single-layer-edge-pair-lab-model.js): Intro / Practice / Stretch.
If a snippet is no longer found (the lab or the shared file changed in eda-learning), the build stops, so a
half-translated lab is never published.

JS_PATCH lists the replacements build_site.py applies to the ZH copy of the lab's own strings module. The Chinese
strings were written already localized (they quote the Chinese chrome buttons 开始 / 检查), so the list is empty.

Paths are relative to docs/zh/. Challenge ids, CSS classes, shape names (A, B, C, D, V, P, Q, E, F, S1-S3) and
numbers stay as they are. Vocabulary: 层 (layer), 图形 (shape), 间距 (gap), 限制 (limit), 标记 (marker),
对 (pair), 邻居 (neighbor), 相接 (touching), 重叠 (overlap), 规则 (rule), 测量器 (measurer), 判定 (verdict),
挑战 (challenge), 基准 (golden), 芯片 (chip).
"""

LAB = "tools/single-layer-edge-pair/"
UI = "assets/clustering-ui.js"
MODEL = LAB + "single-layer-edge-pair-lab-model.js"

STRINGS = [
    # ---------------- lab page (index.html) ----------------
    (LAB + "index.html", '<html lang="en">', '<html lang="zh">'),
    (LAB + "index.html", "<title>Single-layer edge-pair (space) — EDA Algorithms Platform</title>",
     "<title>单层边对（间距）— EDA Algorithms Platform</title>"),
    (LAB + "index.html", ">Skip to content<", ">跳到内容<"),
    (LAB + "index.html", '<div class="eyebrow">Interactive tool</div>', '<div class="eyebrow">交互工具</div>'),
    (LAB + "index.html", "<h1>Single-layer edge-pair (space)</h1>", "<h1>单层边对（间距）</h1>"),
    (LAB + "index.html",
     "Pick two facing edges, read the gap, record the markers — ten challenges, and nothing passes on load, from a preset or from the study reveal until you do it yourself.",
     "选择两个相对的边，读出间距，记录标记——十个挑战，且在你自己操作之前，加载时、从预设或从学习揭示都不会通过。"),

    # ---------------- shared challenge chrome (clustering-ui.js) ----------------
    (UI, 'statusText: "Idle",', 'statusText: "待机",'),
    (UI, 'setStatus("idle", "Challenge armed — act, then Check");',
     'setStatus("idle", "挑战已开始 — 操作后点击检查");'),
    (UI, 'setStatus("idle", "Starter loaded (reference)");',
     'setStatus("idle", "初始示例已加载（参考）");'),
    (UI, 'setStatus("idle", "Load a challenge with Start");',
     'setStatus("idle", "点击开始加载一个挑战");'),
    (UI, 'setStatus("pass", "PASS");', 'setStatus("pass", "通过");'),
    (UI, 'setStatus("fail", "Not yet — try again or show hint");',
     'setStatus("fail", "还不对 — 再试一次或查看提示");'),
    (UI, 'opts.starterButtonLabel || "Load starter example"',
     'opts.starterButtonLabel || "加载初始示例"'),
    (UI, '"Pick a challenge and click <strong>Start</strong>. The starter example above stays available as a reference — reload it anytime."',
     '"选择一个挑战并点击 <strong>开始</strong>。上方的初始示例始终可作为参考——随时可重新加载。"'),
    (UI, "<h2>Challenges</h2>", "<h2>挑战</h2>"),
    (UI, "${cleared} / ${challenges.length} cleared</span>", "${cleared} / ${challenges.length} 已完成</span>"),
    (UI, '<label for="lab-chal-sel">Pick one</label>', '<label for="lab-chal-sel">选择</label>'),
    (UI, "<strong>Hint:</strong>", "<strong>提示：</strong>"),
    (UI, '${state.challengeOn ? "Restart" : "Start"}', '${state.challengeOn ? "重新开始" : "开始"}'),
    (UI, '${state.challengeHint ? "Hide hint" : "Show hint"}', '${state.challengeHint ? "隐藏提示" : "显示提示"}'),
    (UI, ">Check</button>", ">检查</button>"),
    (UI, ">Next challenge</button>", ">下一个挑战</button>"),
    (UI, ">Stop checking</button>", ">停止挑战</button>"),
    (UI, 'el("h2", { text: "Graph" })', 'el("h2", { text: "芯片" })'),
    (UI, 'el("h2", { text: "Reference / metrics" })', 'el("h2", { text: "参考 / 测量" })'),

    # ---------------- challenge level names (the model) ----------------
    (MODEL, 'level: "Intro",', 'level: "入门",'),
    (MODEL, 'level: "Practice",', 'level: "练习",'),
    (MODEL, 'level: "Stretch",', 'level: "挑战",'),
]

# Replacements applied by build_site.py to the ZH copy of the lab's own strings module (see the docstring).
# The Chinese strings quote the Chinese chrome buttons directly, so nothing needs patching.
JS_PATCH = []
