import random
import json
from sacados.mesures import mesurer, ecrire_csv
from sacados.solveur import qualites

def charger(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    data["objets"] = [tuple(o) for o in data["objets"]]
    return data

GRAINES = [101, 202, 303]
TENTATIVES_PAR_GRAINE = 300

if __name__ == "__main__":
    qualite_6 = charger("instances/qualite_6.json")
    objets, K, V = qualite_6["objets"], qualite_6["capacite"], qualite_6["cible"]

    # uniforme
    lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE)
    ecrire_csv("resultats/p2_qualite6.csv", "qualite_6", "uniforme", None, lignes)
    s, t = sum(l["succes"] for l in lignes), sum(l["tentatives"] for l in lignes)
    print(f"uniforme        : {s}/{t} = {s/t:.3f}")

    # Glouton par valeur (T=0)
    scores_valeur = qualites(objets, "valeur")
    lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE,
                      scores=scores_valeur, T=0)
    ecrire_csv("resultats/p2_qualite6.csv", "qualite_6", "glouton_valeur", 0, lignes)
    s, t = sum(l["succes"] for l in lignes), sum(l["tentatives"] for l in lignes)
    print(f"glouton valeur  : {s}/{t} = {s/t:.3f}  (attendu : 0.000)")

    # Glouton par densité (T=0) 
    scores_densite = qualites(objets, "densite")
    lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE,
                      scores=scores_densite, T=0)
    ecrire_csv("resultats/p2_qualite6.csv", "qualite_6", "glouton_densite", 0, lignes)
    s, t = sum(l["succes"] for l in lignes), sum(l["tentatives"] for l in lignes)
    print(f"glouton densite : {s}/{t} = {s/t:.3f}  (attendu : 1.000)")