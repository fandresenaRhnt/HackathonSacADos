# Sac à dos 0–1 — compte rendu

**Groupe :** 3 étudiantes (5 étudiants au plus) · **Mention et niveau :** IGGLIA 4 A

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| RAHERINANTENAINA Mialy Fandresena | @fandresenaRhnt |
| RAZAFIHARIMANGA Lalasoa Patricia | @lalasoapatricia1406 |
| RANDRIAMBANONA Valisoa Natacha | @VallsRandria |

| | |
|---|---|
| **Dépôt** | https://github.com/fandresenaRhnt/HackathonSacADos |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui |
| **Date du dernier commit** | 03/12/2026 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3.14.10 |
| **Bibliothèques utilisées** (et pourquoi) | `random` (choix aléatoires et graines), `json` (lecture des instances au format JSON), `csv` (enregistrement des résultats de nos expériences dans des fichiers CSV), `math` (calculs, notamment `exp` du softmax) |
| **Générateur pseudo-aléatoire** | Mersenne Twister (module `random` de Python), générateur `rng = random.Random(graine)` initialisé avec la graine |
| **Graines** | 101, 202, 303 |
| **Tentatives par graine et par réglage** | 300 tentatives pour chaque graine, avec le réglage uniforme. |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
py -m experiences.p1_controle
py -m experiences.p2_verif_tirage
py -m experiences.p3_qualite6

del resultats\p3_compromis10.csv #pour eviter les doublons
py -m experiences.p3_temperature
```

Organisation du dépôt (un mot par fichier ou dossier) :

```
sacados/ : Le dossier principal de notre dépôt, contenant les les fichiers des fonctions valider(), choisir()...
experiences/ : appelle les fonctions de sacados avec les graines 101, 202, 303 et écrit les CSV.
resultats/ contient les CSV et l'image de la courbe.
tests/ : Pour effectuer quelques testes simples
README.md : compte rendu
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

| Colonne       | Sens                                                                 |
|---------------|-----------------------------------------------------------------------|
| `instance`    | Nom de l'instance mesurée (`cours_3`, `qualite_6`, `compromis_10`) |
| `politique`   | Règle de choix utilisée : `uniforme`, `glouton_valeur`, `glouton_densite`, ou `softmax` |
| `temperature` | Valeur de T pour le softmax (0,05 ; 0,15 ; 0,30 ; 0,70 ; 2) ; 0 pour un glouton ; vide/`None` pour l'uniforme, qui n'utilise pas de score |
| `graine`      | Graine du générateur pseudo-aléatoire utilisée pour cette série de tentatives (101, 202 ou 303) |
| `tentatives`  | Nombre de tentatives lancées avec cette graine et ce réglage (300 dans nos mesures) |
| `succes`      | Nombre de ces tentatives ayant trouvé un témoin valide |

Le taux de succès d'un réglage se recalcule en sommant `succes` et `tentatives` sur ses 3 graines, puis en divisant : `taux = Σ succes / Σ tentatives`. Nous n'enregistrons pas directement le taux par ligne, pour que le lecteur puisse vérifier le calcul lui-même à partir des données brutes.

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 4 + 3 = 7 | 7 + 5 = 12 | Rejeté : poids 7 > K = 6 (la valeur 12 ≥ 10 suffirait mais 7 dépasse la capacité K) |
| (1, 0, 0) | {A} | 4 | 7 | Rejeté : valeur 7 < V = 10 (le poids 4 ≤ 6 est correct mais 7 ne suffit pas à atteindre le seuil 10
) |
| (0, 1, 1) | {B, C} | 3 + 3 = 6 | 5 + 5 = 10 | Accepté : poids 6 ≤ 6 et valeur 10 ≥ 10 |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Le seul témoin valide est {B, C}. À la première étape, le sac est vide et les trois objets tiennent, donc chacun est tiré avec la probabilité 1/3.

- On tire A (probabilité 1/3) : poids 4, valeur 7 < 10. Ni B ni C ne tient (4 + 3 = 7 > 6), la liste est épuisée : **échec**.
- On tire B (probabilité 1/3) : poids 3, valeur 5 < 10. A ne tient plus (3 + 4 = 7 > 6), seul C est admissible et il est tiré avec la probabilité 1 : poids 6, valeur 10 : **succès**.
- On tire C (probabilité 1/3) : par symétrie, B est tiré ensuite avec la probabilité 1 : **succès**.

P(succès) = 1/3 × 0 + 1/3 × 1 + 1/3 × 1 = **2/3 ≈ 0,667**

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : les objets sont représentés par une liste de dictionnaires {"nom": "A", "poids": 4, "valeur": 7}, avec la capacité K et la valeur cible V. Une décision x est vue comme une liste binaire (xᵢ = 1 si l'objet i est pris, 0 sinon) ; dans notre code, elle est représentée par la liste des indices des objets pris, par exemple [1, 2] pour {B, C}. Le témoin est une telle liste d'indices qui respecte les contraintes de capacité et de valeur.
- Ce que vérifie notre fonction de validation, dans quel ordre : valider() vérifie d'abord l'absence de doublons dans les indices, puis la validité de chaque indice (entier compris entre 0 et le nombre d'objets moins 1) en cumulant le poids et la valeur. Enfin, elle vérifie que le poids total ne dépasse pas la capacité K et que la valeur totale atteint au moins la cible V. Elle renvoie True si la sélection est valide, sinon False.
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête : tentative() commence avec une sélection vide. À chaque tour, si la valeur emportée atteint V, elle appelle valider() et renvoie les indices si la sélection est valide. Sinon elle construit la liste des candidats : les objets pas encore choisis (xⱼ = 0) dont l'ajout respecte la capacité, c'est-à-dire poids_total + objets[i][0] <= K. S'il n'y a plus aucun candidat, elle s'arrête et renvoie None (échec). Sinon, choisir() tire un candidat au hasard, on l'ajoute à la sélection et on recommence.

### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | 300 | 196 | 65,3 % |
| `cours_3` | 202 | 300 | 198 | 66,0 % |
| `cours_3` | 303 | 300 | 201 | 67,0 % |
| **Total** | | 900 | 595 | 66,1 % |

Écart entre notre prédiction et notre mesure, et explication :

Notre prédiction était de 66,7 % (2/3 : l'échec n'arrive que si A est tiré en premier). Nous avons mesuré 595 succès sur 900 tentatives, soit 66,1 %, un écart de 0,6 point. Cet écart s'explique par le caractère aléatoire du tirage : pour 900 tentatives, l'écart-type théorique est d'environ 1,6 point (racine de p(1 − p)/n avec p = 2/3), et l'écart observé est bien inférieur. Les taux par graine (65,3 %, 66,0 % et 67,0 %) restent aussi dans la marge attendue pour 300 tentatives (environ 2,7 points). La mesure est compatible avec la prédiction.

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :
Le solveur renvoie INCONNU quand toutes les tentatives échouent, parce que chaque tentative est un tirage aléatoire qui n'explore qu'un seul chemin parmi les combinaisons possibles : un échec ne prouve donc pas qu'il n'existe aucune solution. Ce que l'on peut conclure : si une tentative réussit, on obtient un témoin que `valider` confirme, donc la réponse OUI est certaine ; si le budget est épuisé sans succès, on peut seulement dire qu'aucune solution n'a été trouvée avec ce budget, et plus le budget est grand, plus l'existence d'une solution devient peu plausible (sur `cours_3`, échouer 300 fois de suite a une probabilité de (1/3)^300, pratiquement nulle). Ce que l'on ne peut pas conclure : que l'instance est impossible, car une solution peut exister avec une probabilité de tirage très faible, et le budget peut être trop petit pour la trouver.

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**
Le solveur renvoie `INCONNU` lorsque toutes les tentatives autorisées par le budget échouent à trouver un témoin valide.

On peut conclure :
- si une tentative réussit, `valider` confirme le témoin, donc la réponse `OUI` est certaine ;
- si le budget est épuisé sans succès, aucun témoin n'a été trouvé avec ce budget. Plus le budget est grand, moins une solution « facile à tirer » est plausible (sur `cours_3`, échouer 300 fois de suite a une probabilité de (1/3)^300).

On ne peut pas conclure que l'instance est impossible : une solution peut avoir une probabilité de tirage très faible, et le budget peut être trop petit pour la trouver. Prouver l'impossibilité demande une méthode exhaustive ou une preuve mathématique.

Ainsi, `INCONNU` ne signifie pas `NON`.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- Premier choix du glouton par valeur : l'objet (9, 19) notons pas X car son score qualites est 19 contre 5 pour chacun des cinq objets (2, 5) notons par Y ; conséquence sur le remplissage : après avoir pris X, il ne reste que 10 − 9 = 1 kg de capacité. Aucun objet Y (poids 2) ne peut plus entrer. Le sac reste bloqué à une valeur de 19, alors que la cible est 25 : le glouton par valeur échoue systématiquement (taux de succès attendu : 0 %)
- Premier choix du glouton par densité :un objet Y (2, 5), au hasard parmi les cinq, car leur score qualite = 5/2 = 2,5 dépasse celui de X (19/9 ≈ 2,111).; conséquence sur le remplissage : une fois le premier Y pris, il reste 8 kg, ce qui exclut déjà X (9 kg) pour toujours. Le solveur continue donc à empiler des Y : après le cinquième, le poids total est 10 ≤ 10 et la valeur totale est 25 ≥ 25. Le glouton par densité réussit systématiquement (taux de succès attendu : 100 %), quel que soit l'ordre dans lequel les cinq Y identiques sont tirés

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

…Notre fonction `choisir(candidats, scores, T, rng)` ne tire qu'un seul nombre u dans [0, 1[ par choix, avec le générateur initialisé par la graine, ce qui rend les résultats reproductibles.

- **Probabilités** : pour T > 0, on calcule m = max des scores des candidats admissibles, aᵢ = exp((qᵢ − m) / T), puis Pᵢ = aᵢ / Σ aⱼ. Retrancher m évite les dépassements de capacité (le plus grand terme vaut exp(0) = 1).
- **Cumul** : on parcourt les candidats dans l'ordre en cumulant les Pᵢ, et on renvoie le premier dont le cumul dépasse strictement u.
- **Arrondis** : si, à cause des arrondis flottants, aucun cumul ne dépasse u (par exemple un cumul final de 0,9999999), on renvoie le dernier candidat.
- **Glouton (T = 0)** : on garde les candidats de score maximal et on en tire un uniformément avec le même u (indice ⌊u × k⌋ parmi les k ex æquo).
- **Uniforme** : sans scores, on renvoie le candidat d'indice ⌊u × nombre de candidats⌋.

Vérification : sur `cours_3` avec les densités brutes et T = 0,10, u = 0,60 renvoie B, ce qui correspond à notre calcul à la main de la question 5.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | 7/4 = 1,75 | 1 | 0,5350 | 0,5350 |
| B | 5/3 ≈ 1,6667 | 0,4346 | 0,2325 | 0,7675 |
| C | 5/3 ≈ 1,6667 | 0,4346 | 0,2325 | 1,0000 |

Somme des probabilités : 0,5350 + 0,2325 + 0,2325 = 1,0000 · Objet tiré pour u = 0,60 : **B** (le cumul de A, 0,5350, ne dépasse pas 0,60, alors que celui de B, 0,7675, le dépasse).

Méthode : m = max qⱼ = 1,75 ; aᵢ = exp((qᵢ − m) / T) avec T = 0,10 ; Pᵢ = aᵢ / Σ aⱼ. A a la plus forte densité, donc la plus forte probabilité. B et C ont la même densité, donc la même probabilité.

### Question 6 — Vérification et mesures

**Vérification du tirage pondéré**

Le programme a effectué 10 000 tirages. Les fréquences observées sont proches des probabilités attendues.

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | 0.5350 (53.50 %) | 0.5323 (53.23 %) |
| B | 0.2325 (23.25 %) | 0.2349 (23.49 %) |
| C | 0.2325 (23.25 %) | 0.2329 (23.29 %) |

**Mesures sur `qualite_6` (scores normalisés)**

| Politique | Succès / tentatives | Taux |
|---|---|---|
| Uniforme | 751 / 900 | 83.4 % |
| Glouton par valeur | 0 / 900 | 0 % |
| Glouton par densité | 900 / 900 | 100 % |

**Analyse et comparaison des deux gloutons**

Les résultats montrent que les deux stratégies gloutonnes ont des comportements très différents.

- Le glouton par valeur obtient un taux de réussite de 0 %. Il ne trouve aucune solution satisfaisant le critère de qualité.
- Le glouton par densité obtient un taux de réussite de 100 %. Il trouve une solution valide à chaque tentative.
- La politique uniforme obtient un taux intermédiaire de 83,4 %.

Ainsi, les résultats correspondent aux comportements attendus : le glouton par densité est très efficace sur l'instance `qualite_6`, tandis que le glouton par valeur échoue systématiquement. Cela montre que le choix d'une stratégie de sélection adaptée est important pour obtenir de bonnes solutions.
---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

Si le tirage favorise presque toujours le plus grand score, l'algorithme risque de choisir l'objet A en premier. Comme son poids est 4, il ne reste que 2 unités de capacité. Il devient alors impossible de choisir B et C ensemble, donc d'atteindre la cible 10.

Si les dix objets sont presque équiprobables, l'algorithme risque de choisir un objet de faible valeur en premier. Cela peut empêcher de sélectionner la combinaison B + C, qui permet d'atteindre exactement la cible 10.

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | N / 900 | (N / 900) × 100 % |
| Glouton par densité (T = 0) | 0 / 900 | 0,0 % |
| T = 0,05 | 341 / 900 | 37,9 % |
| T = 0,15 | 503 / 900 | 55,9 % |
| T = 0,30 | 390 / 900 | 43,3 % |
| T = 0,70 | 121 / 900 | 13,4 % |
| T = 2 | 42 / 900 | 4,7 % |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](resultats/courbe_temperature.png)

**Meilleur réglage essayé :** T = 0,15, avec un taux de succès d'environ 503/900 = 0,5589
(55,9 % contre 2,1 % pour l'uniforme et 0 % pour le glouton pur)

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

Le glouton (T = 0) choisit toujours l'objet A en premier, car sa densité
(1,75) est la meilleure de tous les objets. Mais une fois A pris, il ne reste
que 2 kg dans le sac, et aucun autre objet ne pèse moins de 3 kg : le sac reste
bloqué à une valeur de 7, loin de la cible de 10. C'est pour ça que le glouton
échoue à 100 % des tentatives (0/900)

Avec une petite température comme T = 0,15, le tirage n'est plus obligé de
prendre A : B et C, qui ont presque la même densité (1,667), ont une vraie
chance d'être tirés en premier. Si B (ou C) est pris en premier, il reste
3 kg de capacité, et les objets encore admissibles pour le deuxième tirage
sont alors C (ou B) et les sept objets D (poids 3, valeur 1), soit 8 candidats.
Comme B et C ont une bien meilleure densité que les D, ils restent nettement
favorisés au deuxième tirage aussi, donc la tentative a une bonne chance de
réussir en prenant B puis C (ou l'inverse)

Pour des températures plus grandes (0,70 puis 2), les probabilités deviennent
presque égales entre tous les objets, comme dans le tirage uniforme. Le
problème, c'est qu'il y a 7 objets D contre seulement 3 objets utiles (A, B, C),
donc la plupart des tirages tombent sur un D, qui ne sert à rien pour la cible.
Le taux retombe alors vers la valeur de l'uniforme (≈ 2,1 %)

Le meilleur réglage, T = 0,15, est donc un compromis : assez petit pour éviter
presque toujours le piège de l'objet A, mais assez grand pour ne pas s'enfermer
dans ce piège comme le ferait un glouton pur, et laisser B et C être choisis
assez souvent avant les sept objets D

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : …

1. Deux cibles sur la même instance : …
2. Les trois tailles à fraction d'optimum fixée : …
3. Comparaison des deux familles : …
4. Effet de la taille, conclusion : …
5. Comment interpréter un taux mesuré de 0 % : …

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

La partie du tirage qui serait réutilisable pour choisir le prochain token d'un modèle de langage est la celle de choisir_softmax, les scores proviendraient d'un RNA

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

Toutes les stratégies ne sont pas mauvaises ni bonnes en soi. Cela dépend de la présence ou
non d'un piège dans l'instance

Quand il n'y a pas de piège, l'uniforme suffit déjà très bien. Sur `cours_3`,
l'uniforme réussit 595/900 = 0,661 tentatives, proche de notre prédiction
théorique de 0,667 (2/3). Sur qualite_6, il réussit même 751/900 = 0,834,
car la plupart des combinaisons tirées au hasard finissent par atteindre la
cible

Le glouton pur (T = 0) lui par contre est fragile car:
Sur qualite_6, le glouton par valeur échoue à 100 % (0/900), car il prend
toujours le gros objet (9, 19) qui bloque toute la capacité restante, alors que
le glouton par densité réussit à 100 % (900/900), car il prend toujours les
petits objets rentables qui remplissent le sac exactement. Même constat sur
compromis_10 : le glouton par densité échoue à 100 % (0/900), car il tombe
toujours sur l'objet A, qui bloque la suite. DOnc il dépend d'un bon critère

Sur une instance avec un piège ET des leurres, ni le glouton ni l'uniforme ne
suffisent : il faut une température intermédiaire. Sur compromis_10,
l'uniforme ne réussit que 19/900 = 0,0211 (proche de notre calcul théorique de
2,5 %), car il se noie parmi les sept objets leurres D. Le glouton échoue
totalement (0/900) à cause du piège de l'objet A. C'est le softmax à
T = 0,15 qui obtient le meilleur résultat de toutes nos mesures :
503/900 = 0,5589, soit presque 56 % de réussite

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| RANDRIAMBANONA Valisoa Natacha | Claude (Anthropic), via claude.ai | Comprendre l'énoncé et les notions (graine, validateur), vérifier un calcul, rédiger une première version de réponses, écrire le code de `choisir`, apprendre à utiliser GitHub et Git | Partie 1 question 1 ; Partie 2 questions 4 et 5 ; prise en main de GitHub (dépôt, clone, pull, push) |
| RAZAFIHARIMANGA Lalasoa Patricia | Claude (Anthropic) et ChatGPT (OpenAI) | Comprendre les consignes, apprendre le fonctionnement des fonctions Python, mieux comprendre les choix d'implémentation, comprendre les méthodes de vérification et de mesure, et améliorer la compréhension des algorithmes utilisés. | Partie 1 : question 2 (fonctions `valider()`, `choisir()` et `tentative()`) ; Partie 2 : questions 2 et 3 (choix d'implémentation), question 6 (vérification et mesures), fonction `qualites()` ; Partie 3 : question 7 (mesures avec les graines 101, 202, 303 et 300 tentatives par graine). |
| RAHERINANTENAINA Mialy Fandresena | Claude Sonnet 5.5, haiku 5.5 et ChatGPT | Comprendre le sujet, comprendre les polycopies et les attentes du cours, coder une fonction, rédiger de manière claire nos pensées certaines explications | le dossier experiences/, solveur.py, mesures.py et README.md, partie 1 et 3 |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

Membre concerné : RANDRIAMBANONA Valisoa Natacha

1. « Aidez moi à résoudre l'exercice , la question 1 de la partie 1» (énoncé en PDF joint)
   - *Objectif :* obtenir le calcul de la question 1 (poids, valeur, verdict, probabilité de succès) pour le comparer à notre propre calcul.
2. « c'est quoi le graine et comment est le verdict des validateurs »
3. « je veux que vous me guider pas à pas à faire mon premier dépôt, avec la description et les autres options »
4. « comment faire sorte que seulement la partie que j'ai fait est copié ou enregistré dans notre dépot de projet ensemble dans le repo de notre groupe »
5. « Aidez à comprendre et repondre la question 5 de la partie 2 »
6. «  obtenir une explication et un code pour `choisir` (glouton et softmax) à tester et à adapter.»

Membre concerné : RAHERINANTENAINA Mialy Fandresena
-J'aimerais que tu te comportes comme un prof d'info ou même mieux, un coach qui forme vraiment. Nous allons parler d'algorithmique avancée, je vais te fournir le slide du cours ainsi que la polycopie et tu devras m'apprendre de quoi le cours parle sur chaque section. Attention, je suis peut-etre en M1 en informatique mais considère que je suis en premiere annee, pour que l'apprentissage passe vraiment. Tu peux par exemple m'indiquer "regarde la page 2 du slide, cela veut dire..." Si tu as des questions pour moi poses-les afin d'ameliorer l'apprentissage. Le mieux serait que tu eclaircisse sur les termes techniques notamment.
-Nous utilisons python, aides-moi d'abord a structure le repo git, quels fichiers utilise/creer? j'ai decide d'utiliser une autre branche dev autre que main pour pouvoir travailler plus clairement
-Actuellement, notre groupe travail sur la partie 1, je suis chargé de repondre à la question 3 de la partie 1, est-ce qu'elle depend de la question 2? Quels fichier est concerné pour repondre à cette question 3?



### Ce que nous avons fait des réponses


| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Partie 1, question 1 | Le tableau des trois décisions et la prédiction 2/3, après les avoir refaits à la main | Nous avons ajouté la raison du rejet dans chaque ligne du tableau | Rien |
| Partie 2, question 4 (`choisir`) | L'idée générale : un seul tirage u, cumul strict, dernier candidat si arrondis | Nous avons adapté le code à notre propre structure (noms, représentation des objets) | Rien pour l'instant |
| Partie 2, question 5 | Le calcul de aᵢ, Pᵢ et des cumuls | Nous avons recalculé à la main et recopié les valeurs dans le tableau | Rien |
| README.md et GitHub | Les étapes pour créer le dépôt, faire `git pull` et pousser notre part | Nous avons suivi les étapes avec notre propre dépôt et nos propres noms | Rien |

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

Nous n'avons pas pris les réponses de l'IA pour acquises. Pour la question 1, nous avons refait les additions de poids et de valeur à la main, puis nous avons comparé la prédiction 2/3 avec le taux mesuré par notre programme sur `cours_3`. Pour les questions 4 et 5, nous avons recalculé les probabilités à la main (somme égale à 1, objet tiré pour u = 0,60) et nous avons exécuté notre fonction `choisir` pour retrouver le même résultat.

Limite repérée : l'IA ne connaissait pas nos fichiers JSON ni notre code, et le code qu'elle a proposé n'a pas été exécuté par elle. C'est donc à nous de le tester sur nos instances. Nous avons aussi fait attention aux noms de fichiers, car le modèle s'appelle `RENDU_README.md` alors que le rendu doit s'appeler `README.md`.

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| RANDRIAMBANONA Valisoa Natacha | Toutes les partie où l'on devait effectuer des calculs à la main et notamment verification des resultats donnees par le solveur: Partie 1 question 1 ; Partie 2 questions 4 et 5 ainsi que reponses a plusieurs questions dans le compte-rendu README.md |
| RAHERINANTENAINA Mialy Fandresena | Organisation des dossiers, appel des fonctions écrites dans sacados/solveur.py, les fichiers de experiences/, fonction tentative(), ecriture des fichiers csv, etblissement de la courbe avec Excel |
| RAZAFIHARIMANGA Lalasoa Patricia | Ecriture et tests des fonctions principales de sacados/solveur.py, fonction valider(), choisir(), la fonction de qualites(), calculs a la main, verification des resultats obtenus dans resultats/|

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

Documentation officielle de python:https://docs.python.org/3/
Documentation officielle de git: https://git-scm.com/docs/git
Youtube pour des videos tutoriels sur le problème de sac à dos
Cours de Python en L3 (Pour les notions sur les fichiers)

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| RAHERINANTENAINA Mialy Fandresena | 02/12/26 |
| RAZAFIHARIMANGA Lalasoa Patricia | 02/12/26 |
| RANDRIAMBANONA Valisoa Natacha | 02/12/26 |
