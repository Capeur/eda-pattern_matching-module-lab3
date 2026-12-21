# Exemples — Lab 03 : paire de bords sur une couche (espace)

**Objectif.** Étant donnés des rectangles sur des couches nommées et une règle `min_space` par couche, trouver
chaque paire de **formes voisines d'une même couche dont les bords verticaux face à face sont plus proches que la
limite**, et produire un **marqueur d'espace** par paire en infraction. Sur la puce canonique
(`examples/tiny_patterns.json`, introduite dans le Lab 02 — comme vous l'y avez vu, chaque rectangle a quatre
bords), la réponse est exactement **un** marqueur : `{A, B}`, écart **1**, limite **2**.

Tout ce qui suit est produit par le vérificateur ; lancez-le vous-même :

```bash
python3 examples/single_layer_edge_pair_check.py --show        # chaque table, avec le détail complet
python3 examples/single_layer_edge_pair_check.py --vs-node     # + parité 0-DELTA avec le cœur JavaScript
```

## API (ce qu'il faut implémenter)

```python
def projects_overlap(a, b) -> bool:
    """Chevauchement strict des intervalles en y : a['y0'] < b['y1'] and b['y0'] < a['y1'].
    Le contact en y (b['y0'] == a['y1']) N'EST PAS un chevauchement."""

def horiz_gap(a, b) -> int | None:
    """Écart entre les bords verticaux face à face ; None quand les projections en y se manquent.
    b.x0 - a.x1 quand a est à gauche de b (a.x1 <= b.x0) ; le miroir quand b est à gauche de a ;
    0 en cas de contact en x ou de chevauchement en x."""

def match_space(shapes, min_space, layer="M1") -> list[dict]:
    """Tous les marqueurs d'espace sur `layer` (voir les règles exactes ci-dessous)."""
```

Les formes sont des dicts `{"id", "layer", "x0", "y0", "x1", "y1"}` (coordonnées entières — le vérificateur
refuse toute entrée non entière). `min_space` associe un nom de couche à sa limite, par exemple `{"M1": 2, "M2": 2}`.
Vérifiez votre fichier avec `python3 examples/single_layer_edge_pair_check.py --impl mon_impl.py` ;
les fonctions manquantes sont signalées `SKIP`.

## Les règles exactes

1. **Le filtre de couche d'abord.** Seules les formes avec `layer ==` la couche demandée sont appariées ; les
   paires inter-couches ne se forment jamais. Une couche sans règle `min_space` donne `[]` (ignorée).
2. **L'ordre des paires.** Les paires sont parcourues dans l'ordre d'entrée (`i < j`) sur les formes de la couche
   dans l'ordre d'entrée.
3. **Paire candidate.** Les projections en y doivent se chevaucher **strictement** : `a.y0 < b.y1 and b.y0 < a.y1`.
   Le contact en y n'est pas un chevauchement, donc les formes qui se touchent en y ne sont **pas voisines**.
4. **Écart.** `horiz_gap` renvoie `None` sans chevauchement en y ; `b.x0 - a.x1` quand `a` est à gauche de `b`
   (`a.x1 <= b.x0`) ; le miroir sinon ; **0 en cas de contact en x ou de chevauchement en x**.
5. **Verdict.** Un marqueur n'est produit que quand `gap < min_space[layer]` — **strict** : un écart exactement
   égal à la limite **passe**. Comme le contact donne un écart 0 et que `0 < limit`, **le contact viole**.
6. **Formes du marqueur.** Ordonnées `[gauche, droite]` selon `x0` (égalité : ordre d'entrée), quel que soit
   l'ordre d'entrée.
7. **Schéma du marqueur.** `{"type": "space", "layer": layer, "shapes": [gauche, droite],
   "value": gap, "limit": min_space[layer]}` ; la **liste** des marqueurs suit l'ordre des paires d'entrée (`i < j`).

## Pseudo-code

```text
match_space(shapes, min_space, layer):
    limit = min_space[layer]                      # pas de règle pour cette couche -> []
    if limit is missing: return []
    layer_shapes = formes sur `layer`, dans l'ordre d'entrée
    markers = []
    for i, a in enumerate(layer_shapes):
        for b in layer_shapes[i+1:]:              # ordre des paires d'entrée (i < j)
            if not (a.y0 < b.y1 and b.y0 < a.y1): # chevauchement strict en y ; le contact en y est exclu
                continue
            gap = b.x0 - a.x1  si a.x1 <= b.x0
                sinon a.x0 - b.x1  si b.x1 <= a.x0
                sinon 0                            # contact en x / chevauchement en x -> 0 (viole)
            if gap < limit:                        # strict : gap == limit passe
                left, right = par x0 (égalité : ordre d'entrée)
                markers.append({type: "space", layer, shapes: [left, right],
                                value: gap, limit: limit})
    return markers
```

## Tables de référence (collées depuis `python3 examples/single_layer_edge_pair_check.py --show`)

Puce canonique (`tiny_patterns.json`) : A M1 (2,2)-(10,6) · B M1 (11,2)-(15,5) · D M1 (18,2)-(19,8) ·
C M2 (4,8)-(14,12) · V VIA (5,3)-(7,5) ; `min_space` {M1: 2, M2: 2}.

| Paire (M1) | chevauchement en y | Écart | Limite | Verdict | Pourquoi |
|---|---|---|---|---|---|
| A–B | strict oui | 1 | 2 | **marqueur** valeur 1 | 1 < 2 (vérificateur `gap/gap_ab`, `match/canonical_m1`) |
| A–D | strict oui | 8 | 2 | passe | 8 ≥ 2 (`gap/gap_ad`) |
| B–D | strict oui | 3 | 2 | passe | 3 ≥ 2 (`gap/gap_bd`) |

| Table | Attendu | Pourquoi |
|---|---|---|
| `match/canonical_m1` | exactement 1 marqueur `{type: space, layer: M1, shapes: [A, B], value: 1, limit: 2}` | seule A–B viole |
| `match/canonical_m2` | `[]` | une seule forme M2 (C) : aucune paire |
| `match/canonical_via` | `[]` | VIA n'a pas de règle `min_space` : ignorée |
| `match/canonical_m1_reversed` | le même marqueur unique `[A, B]` | l'entrée inversée ne change rien ([gauche,droite] selon x0) |
| `match/p1_touching` | 1 marqueur `[P, Q]` valeur **0** limite 2 | contact en x → écart 0 → 0 < 2 viole |
| `match/p2_ytouch` | `[]` | le contact en y (Q.y0 == P.y1) n'est pas un chevauchement strict ; l'écart en x 1 n'est jamais mesuré |
| `match/p3_equal_limit` | `[]` | écart 2 == limite 2 passe (`<` strict) |
| `match/p4_reversed` | 1 marqueur `[L, R]` valeur 1 | l'ordre d'entrée [R, L] donne quand même [gauche, droite] |
| `match/p5_multi_pair` | 2 marqueurs `[S1,S2]` v1 puis `[S2,S3]` v1 | l'ordre de la liste = ordre des paires d'entrée (i<j) |
| `match/p6_cross_m1` / `p6_cross_m2` | `[]` / `[]` | A (M1) et C (M2) qui se chevauchent ne s'apparient jamais entre couches |
| `match/p7_no_rule` | `[]` | une couche sans règle est ignorée |
| `match/p8_x_overlap` | 1 marqueur `[A, X]` valeur 0 | le chevauchement en x donne aussi un écart 0 → viole |
| `match/p9_disjoint_y` | `[]` | projections en y disjointes → aucune paire de bords face à face |

Fichiers d'exemples supplémentaires (chacun ne fait basculer qu'une idée ; tous dans `examples/`) :

| Fichier | Idée | Résultat du vérificateur (M1) |
|---|---|---|
| `ex_touching.json` | le contact viole | 1 marqueur `[P,Q]` valeur 0 limite 2 |
| `ex_ytouch.json` | le contact en y n'est pas un voisinage | `[]` (l'écart en x 1 aurait violé) |
| `ex_equal_limit.json` | l'égalité passe | `[]` (écart 2 == limite 2) |
| `ex_multi_pair.json` | ordre des paires + [gauche,droite] | 2 marqueurs `[S1,S2]` v1, `[S2,S3]` v1 |
| `ex_cross_layer.json` | le filtre de couche d'abord | M1 `[]` (A–B écart 4 passe), M2 `[]`, VIA `[]` (pas de règle) |
| `ex_limit_flip.json` | la limite fait basculer les verdicts | min_space 4 → 2 marqueurs `[A,B]` v1, `[B,D]` v3 |

Le compromis min_space (l'idée du curseur), formes M1 canoniques, depuis `sweep/limit_sweep` :

| min_space | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| marqueurs | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 3 | 3 |

(les écarts sont 1, 8, 3 : une paire viole exactement quand son écart < la limite.)

## Essayez ceci

```bash
# auto-vérification complète avec chaque table en détail
python3 examples/single_layer_edge_pair_check.py --show

# vérifier votre propre implémentation (SKIP = fonction pas encore écrite)
python3 examples/single_layer_edge_pair_check.py --impl mon_impl.py

# parité 0-DELTA avec le cœur JavaScript du lab dans le navigateur (node requis)
python3 examples/single_layer_edge_pair_check.py --vs-node

# le fichier de données de la scène pattern du lesson-animator (entrée --data de l'étape 5b)
python3 examples/single_layer_edge_pair_check.py --json > /tmp/pattern-data.json
python3 examples/single_layer_edge_pair_check.py --json --data examples/ex_touching.json

# preuve que les tables mordent : chaque fichier wrong/ doit ÉCHOUER (code de sortie 1)
python3 examples/single_layer_edge_pair_check.py --impl examples/wrong/wrong_ytouch_counts.py
python3 examples/single_layer_edge_pair_check.py --impl examples/wrong/wrong_constant_answer.py
```

La galerie `examples/wrong/` — chaque fichier casse exactement une règle et le vérificateur l'attrape :

| Fichier faux | Défaut | Attrapé par |
|---|---|---|
| `wrong_ytouch_counts.py` | chevauchement en y non strict (`<=`) | `p2_ytouch`, `ex_ytouch_m1`, `gap_ytouch`, `ov_ytouch`, quiz q6 |
| `wrong_touching_passes.py` | paires à écart 0 ignorées | `p1_touching`, `p8_x_overlap`, `ex_touching_m1`, quiz q5 |
| `wrong_equal_fails.py` | `gap <= limit` produit | `p3_equal_limit`, `ex_equal_limit_m1`, `limit_sweep`, quiz q7 |
| `wrong_input_order.py` | formes dans l'ordre d'entrée | `p4_reversed`, `canonical_m1_reversed`, quiz q8 |
| `wrong_cross_layer.py` | pas de filtre de couche | `canonical_m1`/`canonical_m2` (marqueur A–V parasite), `p6_cross_*`, `ex_cross_*`, quiz q3 |
| `wrong_constant_answer.py` | référence mémorisée, entrées ignorées | 20 tables match + `limit_sweep` + quiz q5–q8 |

## Questions de départ (demandez *pourquoi*)

- Expliquez en une phrase pourquoi B–D (écart 3) ne produit aucun marqueur alors que A–B (écart 1) en produit un.
- Pourquoi `ex_ytouch.json` ne produit-il aucun marqueur alors que son écart en x est 1 ?
- Pourquoi le contact (écart 0) viole-t-il, alors qu'un écart exactement à la limite passe ?
- Qu'est-ce qui change dans la liste des marqueurs quand les formes d'entrée sont inversées — et qu'est-ce qui ne change pas ?
- Sur `ex_limit_flip.json`, quelles paires violent à min_space 2, à 4 et à 9 ? Pourquoi ?

## Lab suivant

Les règles d'espace comparent **deux** formes. Mais une seule forme peut enfreindre une règle à elle seule — à
partir de quand est-ce trop mince ? Le Lab 04 mesure la plus petite étendue de chaque région.
