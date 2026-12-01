"""Hackathon sac à dos 0-1 : Partie 1 (validation, tirage uniforme, tentative, solveur à budget)."""
import json
import random
import sys


def charger_instance(chemin):
    """Lit un fichier JSON d'instance et renvoie (objets, K, V, noms)."""
    with open(chemin, encoding="utf-8") as f:
        data = json.load(f)
    objets = [tuple(o) for o in data["objets"]]      # (poids, valeur)
    return objets, data["capacite"], data["cible"], data.get("noms")


def valider(objets, K, V, indices):
    """Validateur : indices = liste des objets tels que x_i = 1."""
    n = len(objets)
    if any(i < 0 or i >= n for i in indices):        # indices valides
        return False
    if len(set(indices)) != len(indices):            # pas de doublon
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V                # les deux inégalités


def choisir(candidats, rng):
    """Tire UN indice uniformément parmi les candidats."""
    return candidats[rng.randrange(len(candidats))]


def tentative(objets, K, V, rng):
    """Une tentative : on part du sac vide et on ajoute un objet admissible à la fois.
    Renvoie un témoin validé (liste d'indices) ou None."""
    sac, poids, valeur = [], 0, 0
    while True:
        if valeur >= V:                              # cible atteinte ?
            return sac if valider(objets, K, V, sac) else None
        admissibles = [j for j in range(len(objets))
                       if j not in sac and poids + objets[j][0] <= K]
        if not admissibles:                          # liste épuisée
            return None
        j = choisir(admissibles, rng)
        sac.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]


def taux_succes(objets, K, V, graines=(101, 202, 303), n_tentatives=300):
    """Taux de succès de la tentative uniforme, graine par graine puis global."""
    total = 0
    for g in graines:
        rng = random.Random(g)
        succes = sum(tentative(objets, K, V, rng) is not None
                     for _ in range(n_tentatives))
        print(f"graine {g} : {succes}/{n_tentatives} = {succes / n_tentatives:.3f}")
        total += succes
    taux = total / (len(graines) * n_tentatives)
    print(f"taux global : {taux:.3f}")
    return taux


def solveur_budget(objets, K, V, budget, graine=101):
    """Enchaîne les tentatives jusqu'au premier témoin. Répond OUI (+ témoin) ou INCONNU."""
    rng = random.Random(graine)
    for essai in range(1, budget + 1):
        temoin = tentative(objets, K, V, rng)
        if temoin is not None:
            return "OUI", temoin, essai
    return "INCONNU", None, budget


if __name__ == "__main__":
    chemin = sys.argv[1] if len(sys.argv) > 1 else "cours_3.json"
    objets, K, V, noms = charger_instance(chemin)
    print(f"Instance {chemin} : K={K}, V={V}, objets={objets}")

    # Question 1 : validation des trois décisions
    for x in ([0, 1], [0], [1, 2]):
        print("sac", x, "->", valider(objets, K, V, x))

    # Premier contrôle
    taux_succes(objets, K, V)
    print("solveur à budget (100) :", solveur_budget(objets, K, V, 100))
    print("impossible_3 (V=11)   :", solveur_budget(objets, K, 11, 100))