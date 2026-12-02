import random
import json
from sacados.mesures import mesurer, ecrire_csv
from sacados.solveur import solveur_budget   

GRAINES = [101, 202, 303]
TENTATIVES_PAR_GRAINE = 300

def charger(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    data["objets"] = [tuple(o) for o in data["objets"]]
    return data

cours_3 = charger("instances/cours_3.json")
impossible_3 = charger("instances/impossible_3.json")

if __name__ == "__main__":
    objets, K, V = cours_3["objets"], cours_3["capacite"], cours_3["cible"]

    lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE)
    ecrire_csv("resultats/p1_cours3.csv", "cours_3", "uniforme", None, lignes)

    total_succes = sum(l["succes"] for l in lignes)
    total_tentatives = sum(l["tentatives"] for l in lignes)
    print(f"cours_3 uniforme : {total_succes}/{total_tentatives} "
          f"= {total_succes/total_tentatives:.3f} (prédit : 0.667)")

    rng = random.Random(101)
    reponse, temoin = solveur_budget(objets, K, V, rng, budget=300)
    print("cours_3, solveur à budget :", reponse, temoin)

    objets_imp, K_imp, V_imp = (impossible_3["objets"], impossible_3["capacite"],
                                 impossible_3["cible"])
    rng = random.Random(101)
    reponse, temoin = solveur_budget(objets_imp, K_imp, V_imp, rng, budget=300)
    print("impossible_3, solveur à budget :", reponse, temoin)