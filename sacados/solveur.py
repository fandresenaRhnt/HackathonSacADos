import random
import math

# FONCTION VALIDER (knapsackvalidator)
# Ceci est la fonction qui est partagee pour tous les solveurs

def valider(objets, K, V, indices):

    n = len(objets) # nombre d'objets

    # Verifier les doublons
    if len(indices) != len(set(indices)):
        return False

    poids = 0
    valeur = 0

    for i in indices:

        # Verifier les indices
        if type(i) is not int or i < 0 or i >= n:
            return False

        poids = sum(objets[i][0] for i in indices) # calcul du poids total des objets selectionnes
        valeur = sum(objets[i][1] for i in indices) # calcul de la valeur totale des objets selectionnes

    return poids <= K and valeur >= V

#FONNCTION CHOISIR UNIFORME, GLOUTON ET SOFTMAX selon les scores et temperature que nous obtenons par la fonction choisir
def choisir_uniforme(candidats, rng):
    return rng.choice(candidats)

def choisir_glouton(candidats, scores, rng):
    meilleur = max(scores[j] for j in candidats) 
    ex_aequo = [j for j in candidats if scores[j] == meilleur]
    return rng.choice(ex_aequo)

def choisir_softmax(candidats, scores, T, rng):
    m = max(scores[j] for j in candidats)
    poids = [math.exp((scores[j] - m) / T) for j in candidats]
    somme = sum(poids)
    probas = [p / somme for p in poids]
    u = rng.random()
    cumul = 0.0
    for j, p in zip(candidats, probas):
        cumul += p
        if cumul > u:
            return j
    return candidats[-1]

#FONCTION CHOISIR, etendu

def choisir(candidats, rng, scores=None, T=None):
    if scores == None:
        return choisir_uniforme(candidats, rng)
    if T == 0:
        return choisir_glouton(candidats, scores, rng)
    return choisir_softmax(candidats, scores, T, rng)


# FONCTION TENTATIVE, partant du sac vide

def tentative(objets, K, V, rng, scores=None, T=None):

    indices = []
    poids_total = 0

    while True:

        
        if valider(objets, K, V, indices):
            return indices

        candidats = [
            i for i in range(len(objets))
            if i not in indices
            and poids_total + objets[i][0] <= K # si l'ajout de l'objet ne depasse pas le poids maximum
        ]

        if not candidats:
            return None

        i = choisir(candidats, rng, scores=scores, T=T)

        indices.append(i)

        poids_total += objets[i][0]

#  solveur à budget qui enchaîne les tentatives
def solveur_budget(objets, K, V, rng, budget, scores=None, T=None):
    for _ in range(budget):
        temoin = tentative(objets, K, V, rng, scores=scores, T=T)
        if temoin is not None:
            return "OUI", temoin
    return "INCONNU", None


# FONCTION QUALITES ou scores, selon le critère choisi (valeur ou densité)

def qualites(objets, critere="valeur"):
    if critere == "valeur":
        return [o[1] for o in objets]
    elif critere == "densite":
        return [o[1] / o[0] for o in objets]
    else:
        raise ValueError(f"critère inconnu : {critere}")

# normalisation minmax
def normaliser_minmax(scores):
    """Ramène les scores dans [0, 1], UNE SEULE FOIS par instance
    (sur tous les objets, pas recalculé à chaque étape de la tentative)."""
    lo, hi = min(scores), max(scores)
    if hi == lo:
        return [1.0 for _ in scores]
    return [(s - lo) / (hi - lo) for s in scores]