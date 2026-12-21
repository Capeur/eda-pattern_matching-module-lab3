# Paire de bords sur une couche (espace)

**Module id:** module01-03-single-layer-edge-pair
**Lab:** single-layer-edge-pair
**Tracks:** A (implémentation) · B (lab dans le navigateur)

## Slide 1 — À quelle distance est-ce trop proche ?

À quelle distance est-ce trop proche ? C'est la question à laquelle ce lab répond. Le Lab 02 vous a donné chaque bord de chaque forme. Maintenant nous comparons les bords face à face de deux formes. Une seule paire en infraction peut faire échouer toute une puce. À la fin, vous mesurerez les écarts et lirez les marqueurs vous-même.

## Slide 2 — La puce du Lab 02

C'est la même puce que dans le Lab 02. Cinq rectangles sont posés sur trois couches. A, B et D sont sur M1, C est sur M2, et V est un via. Chaque couche garde sa propre couleur, donc les couches sont faciles à distinguer. Nous comparerons les formes de M1, deux par deux.

## Slide 3 — La règle d'espace

Les formes d'une même couche doivent garder leur distance. La règle s'appelle min space. Elle fixe un écart minimum pour chaque couche. Sur M1, l'espace minimum est deux. Sur M2, il est aussi de deux. Une paire qui se rapproche enfreint la règle.

## Slide 4 — Les bords face à face

Regardez A et B sur M1. Elles sont côte à côte. Le bord droit de A fait face au bord gauche de B. Ce sont les bords face à face de la paire. La distance entre eux s'appelle l'écart. Cet écart est ce que nous mesurons.

## Slide 5 — Pause et devinez

A finit à dix. B commence à onze. L'écart est petit, mais à quel point ? Pause et devinez : l'écart est-il plus petit que deux, ou plus grand ?

## Slide 6 — Plus petit : l'écart est de un

Plus petit. L'écart entre A et B est de un. Mais avant de juger une paire, nous devons nous demander qui compte comme voisin. Deux conditions décident si une paire existe ou non. Nous prendrons les deux conditions une par une.

## Slide 7 — D'abord la même couche

La première condition est la couche. Les deux formes doivent être sur la même couche. C est sur M2, donc C ne s'apparie jamais avec A ou B. Les paires ne se forment qu'à l'intérieur d'une seule couche. Le filtre de couche vient d'abord, avant toute mesure.

## Slide 8 — Une hauteur partagée

La deuxième condition est la hauteur. Laissez tomber une ombre bien droite depuis chaque forme. Les deux ombres doivent partager une hauteur. A couvre les hauteurs de deux à six. B couvre les hauteurs de deux à cinq. Leurs ombres partagent la bande de deux à cinq, appelée le chevauchement de projection.

## Slide 9 — Des hauteurs qui se touchent ne comptent pas

Se toucher n'est pas partager. Si une forme finissait exactement là où l'autre commençait, les ombres ne feraient que se toucher. Une telle paire n'est pas une paire voisine. Il n'y a pas de hauteur partagée, donc pas d'écart à mesurer.

## Slide 10 — Mesurer l'écart

L'écart est une distance horizontale. Prenez le bord gauche de B et soustrayez le bord droit de A. Onze moins dix donne un. Cette différence est l'écart entre A et B. La même soustraction marche pour toute paire face à face. Si B était à gauche de A, nous soustrairions dans l'autre sens.

## Slide 11 — Pause et devinez

Regardez maintenant B et D sur M1. Elles sont aussi côte à côte. Leurs hauteurs se chevauchent aussi. Pause et devinez : l'écart entre B et D est-il plus petit que deux ?

## Slide 12 — Non : l'écart est de trois

Non. L'écart entre B et D est de trois. B finit à quinze, et D commence à dix-huit. Trois est plus que deux, donc cette paire passe. D est plus à droite que B, donc ses écarts sont plus larges. L'écart entre A et D est de huit. Cette paire passe aussi.

## Slide 13 — La comparaison

Voici la comparaison qui décide de tout. Une paire enfreint la règle seulement quand son écart est plus petit que la limite. Si l'écart est plus grand, la paire passe. La limite vient de la couche de la paire.

## Slide 14 — Les paires qui passent ne laissent rien

Une paire qui passe ne laisse rien derrière elle. Pas de marqueur et pas d'enregistrement. Seule une paire en infraction produit un marqueur. Donc la plupart des paires sont vite oubliées.

## Slide 15 — Le marqueur

Quand une paire enfreint la règle, le matcher enregistre un marqueur. Le marqueur nomme la couche de la paire. Il nomme les deux formes, la forme de gauche d'abord. Il enregistre l'écart qu'il a mesuré. Il enregistre la limite qui a été enfreinte.

## Slide 16 — Un marqueur sur cette puce

Les paires sont vérifiées dans l'ordre où les formes sont listées. Sur notre puce, exactement une paire enfreint la règle. Donc exactement un marqueur apparaît. Il nomme A et B, avec un écart de un et une limite de deux. Ce marqueur unique est le résultat que notre vérificateur attend.

## Slide 17 — Pause et devinez

Le via V est sur la même puce que A. Pensez à la couche de chaque forme. Pause et devinez : la paire A et V est-elle vérifiée ?

## Slide 18 — Non : des couches différentes ne s'apparient jamais

Non. V est sur la couche via, et A est sur M1. Des couches différentes ne s'apparient jamais. La couche via n'a aucune règle d'espace. Une couche sans règle est totalement ignorée.

## Slide 19 — Piège un : le contact

Maintenant trois pièges, et le premier est le contact. Deux formes peuvent se toucher exactement, bord à bord. Le contact est le plus près qu'elles puissent être. Leur écart est zéro. Zéro est plus petit que deux, donc le contact enfreint la règle. Une paire en contact reçoit un marqueur avec un écart zéro.

## Slide 20 — Piège deux : l'égalité

Le deuxième piège est l'égalité. Un écart exactement égal à la limite passe. La comparaison est stricte. Seul un écart plus petit enfreint la règle. Un écart de deux contre une limite de deux passe.

## Slide 21 — Piège trois : les mauvais bords

Le troisième piège est de mesurer les mauvais bords. L'écart court entre les bords verticaux face à face. Pas entre les coins, et pas en diagonale. Des distances de coin donneraient la mauvaise réponse.

## Slide 22 — Le compromis

La limite est un compromis. Augmentez-la, et plus de paires cassent. À une limite de quatre, A et B cassent toujours. B et D cassent aussi maintenant, parce que trois est sous quatre. Cela fait deux marqueurs. Baissez-la, et certaines paires recommencent à passer.

## Slide 23 — Pause et devinez

Pensez aux trois écarts de M1. Pause et devinez : à une limite de neuf, combien de marqueurs M1 reçoit-elle ?

## Slide 24 — Trois marqueurs

Trois. Les écarts de M1 sont un, trois et huit. Les trois sont sous neuf, donc les trois paires cassent. Baissez plutôt la limite à un, et aucune paire ne casse du tout. La limite décide à quel point la vérification est stricte.

## Slide 25 — À vous : le lab du navigateur

À vous dans le lab du navigateur. Choisissez deux bords face à face et lisez l'écart. Le badge de verdict vous dit conforme ou violation. La mesure apparaît dès que la paire est complète. Essayez A et B d'abord, puis B et D.

## Slide 26 — À vous : le curseur et la table

Faites glisser le curseur de limite et regardez les marqueurs basculer. La table de trace liste chaque paire candidate, une par ligne. Chaque ligne montre l'écart, la limite et le verdict.

## Slide 27 — À vous : le parcours Python

Sur le parcours Python, appelez la fonction match space sur la couche M1. Vérifiez qu'exactement un marqueur revient. Il doit nommer A et B, avec un écart de un et une limite de deux. Le vérificateur recalcule chaque réponse à partir des formes. Les mêmes règles s'appliquent dans les deux parcours. Ensuite essayez l'exemple du contact et attendez un marqueur avec un écart zéro.

## Slide 28 — Retenez

Retenez. Les voisins partagent une couche et une bande de hauteur. Des hauteurs qui se touchent ne comptent pas. L'écart se mesure entre les bords face à face. Un marqueur n'apparaît que quand l'écart est sous la limite. Les formes en contact enfreignent la règle, et l'égalité passe.

## Slide 29 — La suite

Les règles d'espace comparent deux formes. Mais une seule forme peut enfreindre une règle à elle seule. À partir de quand est-ce trop mince ? Le Lab 04 mesure la plus petite étendue de chaque région.
