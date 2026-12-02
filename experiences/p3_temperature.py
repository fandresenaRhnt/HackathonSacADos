import json
from sacados.mesures import mesurer, ecrire_csv
from sacados.solveur import qualites, normaliser_minmax

def charger(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    data["objets"] = [tuple(o) for o in data["objets"]]
    return data

GRAINES = [101, 202, 303]
TENTATIVES_PAR_GRAINE = 300
TEMPERATURES = [0.05, 0.15, 0.30, 0.70, 2]
CSV = "resultats/p3_compromis10.csv"

if __name__ == "__main__":
    compromis_10 = charger("instances/compromis_10.json")
    objets = compromis_10["objets"]
    K, V = compromis_10["capacite"], compromis_10["cible"]

    # Normalisation UNE SEULE FOIS, sur tous les objets de l'instance
    densites = qualites(objets, "densite")
    densites_norm = normaliser_minmax(densites)

    # Uniforme
    lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE)
    ecrire_csv(CSV, "compromis_10", "uniforme", None, lignes)
    s, t = sum(l["succes"] for l in lignes), sum(l["tentatives"] for l in lignes)
    print(f"uniforme        : {s}/{t} = {s/t:.4f}")

    # Glouton par densité (T = 0) 
    lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE,
                      scores=densites_norm, T=0)
    ecrire_csv(CSV, "compromis_10", "glouton_densite", 0, lignes)
    s, t = sum(l["succes"] for l in lignes), sum(l["tentatives"] for l in lignes)
    print(f"glouton densite : {s}/{t} = {s/t:.4f}")

    #Softmax aux températures demandées 
    for T in TEMPERATURES:
        lignes = mesurer(objets, K, V, GRAINES, TENTATIVES_PAR_GRAINE,
                          scores=densites_norm, T=T)
        ecrire_csv(CSV, "compromis_10", "softmax", T, lignes)
        s, t = sum(l["succes"] for l in lignes), sum(l["tentatives"] for l in lignes)
        print(f"T={T:<5}        : {s}/{t} = {s/t:.4f}")