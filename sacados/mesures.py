#mesure le taux de reglage sur plusieurs tentatives, pour voir si le solveur est efficace
#ecrit un fichier csv avec les resultats
import random
import csv
from sacados.solveur import valider, tentative, solveur_budget

def mesurer(objets, K, V, graines, n_tentatives, scores=None, T=None):
    #Lance n_tentatives pour chaque graine.
    #Renvoie une liste de dicts, un par graine.
    lignes = []
    for graine in graines:
        rng = random.Random(graine) #generateur de nombres pseudo-aleatoires
        reussites = 0
        for _ in range(n_tentatives):
            temoin = tentative(objets, K, V, rng, scores=scores, T=T)
            if temoin is not None:
                reussites += 1
        lignes.append({
            "graine": graine,
            "tentatives": n_tentatives,
            "succes": reussites,
            "taux": reussites / n_tentatives if n_tentatives > 0 else 0,
        })
    return lignes

def ecrire_csv(chemin, instance, politique, T, lignes):
    #   Ajoute les lignes de mesures au fichier CSV chemin.
    #   Colonnes : instance, politique, temperature, graine, tentatives, succes.
    existe_deja = False
    try:
        with open(chemin, "r"):
            existe_deja = True
    except FileNotFoundError:
        pass

    with open(chemin, "a", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["instance", "politique", "temperature",
                           "graine", "tentatives", "succes"]
        )
        if not existe_deja:
            writer.writeheader()
        for ligne in lignes:
            writer.writerow({
                "instance": instance,
                "politique": politique,
                "temperature": T,
                "graine": ligne["graine"],
                "tentatives": ligne["tentatives"],
                "succes": ligne["succes"],
            })