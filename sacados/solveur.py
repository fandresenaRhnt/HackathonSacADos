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


# FONCTION TENTATIVE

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


def solveur_budget(objets, K, V, rng, budget, scores=None, T=None):
    for _ in range(budget):
        temoin = tentative(objets, K, V, rng, scores=scores, T=T)
        if temoin is not None:
            return "OUI", temoin
    return "INCONNU", None


# FONCTION QUALITES

def qualites(objets, critere="valeur"):
    if critere == "valeur":
        return [o["valeur"] for o in objets]
    elif critere == "densite":
        return [o["valeur"] / o["poids"] for o in objets]
    else:
        raise ValueError(f"critère inconnu : {critere}")