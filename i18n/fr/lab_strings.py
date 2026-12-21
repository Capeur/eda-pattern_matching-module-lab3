"""French text for the Lab 03 browser lab (single-layer edge-pair, space), except the lab's own strings module.

Every word of the lab's own UI lives in platform/tools/single-layer-edge-pair/single-layer-edge-pair-strings.js,
which carries its English and French copies in ONE file (STRINGS.en / STRINGS.fr, same shape — checked on every
build by tools/strings_shape.mjs). build_site.py gives the French lab that same file with DEFAULT_LANG patched to
"fr", so no second strings file can drift.

What is left here are exact (file, English snippet, French text) replacements for:
  - the lab page (index.html): lang attribute, title, skip link, eyebrow, h1, lead;
  - the shared challenge chrome (assets/clustering-ui.js): status texts, buttons, headings, progress word;
  - the model's challenge level names (single-layer-edge-pair-lab-model.js): Intro / Practice / Stretch.
If a snippet is no longer found (the lab or the shared file changed in eda-learning), the build stops, so a
half-translated lab is never published.

JS_PATCH lists the replacements build_site.py applies to the FR copy of the lab's own strings module: the clone's
French texts were written against the English chrome (they quote the Start / Check buttons); the site translates
the chrome, so the site's French copy quotes the French buttons instead. The clone's file is never edited.

Paths are relative to docs/fr/. Challenge ids, CSS classes, shape names (A, B, C, D, V, P, Q, E, F, S1-S3) and
numbers stay as they are. Vocabulary: couche (layer), forme (shape), écart (gap), limite (limit), marqueur
(marker), paire (pair), voisin (neighbor), contact (touching), chevauchement (overlap), règle (rule),
mesureur (measurer), verdict, défi (challenge), référence (golden), puce (chip).
"""

LAB = "tools/single-layer-edge-pair/"
UI = "assets/clustering-ui.js"
MODEL = LAB + "single-layer-edge-pair-lab-model.js"

STRINGS = [
    # ---------------- lab page (index.html) ----------------
    (LAB + "index.html", '<html lang="en">', '<html lang="fr">'),
    (LAB + "index.html", "<title>Single-layer edge-pair (space) — EDA Algorithms Platform</title>",
     "<title>Paire de bords sur une couche (espace) — EDA Algorithms Platform</title>"),
    (LAB + "index.html", ">Skip to content<", ">Aller au contenu<"),
    (LAB + "index.html", '<div class="eyebrow">Interactive tool</div>', '<div class="eyebrow">Outil interactif</div>'),
    (LAB + "index.html", "<h1>Single-layer edge-pair (space)</h1>", "<h1>Paire de bords sur une couche (espace)</h1>"),
    (LAB + "index.html",
     "Pick two facing edges, read the gap, record the markers — ten challenges, and nothing passes on load, from a preset or from the study reveal until you do it yourself.",
     "Choisissez deux bords face à face, lisez l'écart, enregistrez les marqueurs — dix défis, et rien ne passe au chargement, depuis un préréglage ou depuis la révélation d'étude tant que vous ne l'avez pas fait vous-même."),

    # ---------------- shared challenge chrome (clustering-ui.js) ----------------
    (UI, 'statusText: "Idle",', 'statusText: "En attente",'),
    (UI, 'setStatus("idle", "Challenge armed — act, then Check");',
     'setStatus("idle", "Défi lancé : agissez, puis Vérifiez");'),
    (UI, 'setStatus("idle", "Starter loaded (reference)");',
     'setStatus("idle", "Exemple de départ chargé (référence)");'),
    (UI, 'setStatus("idle", "Load a challenge with Start");',
     'setStatus("idle", "Lancez un défi avec Commencer");'),
    (UI, 'setStatus("pass", "PASS");', 'setStatus("pass", "RÉUSSI");'),
    (UI, 'setStatus("fail", "Not yet — try again or show hint");',
     'setStatus("fail", "Pas encore : réessayez ou affichez l\'indice");'),
    (UI, 'opts.starterButtonLabel || "Load starter example"',
     'opts.starterButtonLabel || "Charger l\'exemple de départ"'),
    (UI, '"Pick a challenge and click <strong>Start</strong>. The starter example above stays available as a reference — reload it anytime."',
     '"Choisissez un défi et cliquez sur <strong>Commencer</strong>. L\'exemple de départ ci-dessus reste disponible comme référence : rechargez-le quand vous voulez."'),
    (UI, "<h2>Challenges</h2>", "<h2>Défis</h2>"),
    (UI, "${cleared} / ${challenges.length} cleared</span>", "${cleared} / ${challenges.length} réussis</span>"),
    (UI, '<label for="lab-chal-sel">Pick one</label>', '<label for="lab-chal-sel">Choisir</label>'),
    (UI, "<strong>Hint:</strong>", "<strong>Indice :</strong>"),
    (UI, '${state.challengeOn ? "Restart" : "Start"}', '${state.challengeOn ? "Recommencer" : "Commencer"}'),
    (UI, '${state.challengeHint ? "Hide hint" : "Show hint"}', '${state.challengeHint ? "Masquer l\'indice" : "Afficher l\'indice"}'),
    (UI, ">Check</button>", ">Vérifier</button>"),
    (UI, ">Next challenge</button>", ">Défi suivant</button>"),
    (UI, ">Stop checking</button>", ">Arrêter le défi</button>"),
    (UI, 'el("h2", { text: "Graph" })', 'el("h2", { text: "Puce" })'),
    (UI, 'el("h2", { text: "Reference / metrics" })', 'el("h2", { text: "Référence / mesures" })'),

    # ---------------- challenge level names (the model) ----------------
    (MODEL, 'level: "Intro",', 'level: "Initiation",'),
    (MODEL, 'level: "Practice",', 'level: "Pratique",'),
    (MODEL, 'level: "Stretch",', 'level: "Approfondissement",'),
]

# Replacements applied by build_site.py to the FR copy of the lab's own strings module (see the docstring).
JS_PATCH = [
    ("cliquez sur <strong>Start</strong>", "cliquez sur <strong>Commencer</strong>"),
    ("puis <strong>Check</strong>", "puis <strong>Vérifier</strong>"),
    ("au chargement, au Start, depuis", "au chargement, au démarrage, depuis"),
    ("vos actions depuis Start :", "vos actions depuis Commencer :"),
]
