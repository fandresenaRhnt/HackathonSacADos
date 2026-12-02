import random
import json
from collections import Counter
from sacados.solveur import choisir_softmax

def charger(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    data["objets"] = [tuple(o) for o in data["objets"]]
    return data

cours_3 = charger("instances/cours_3.json")
objets = cours_3["objets"]

# Densités BRUTES (pas de normalisation)
densites = [v / w for (w, v) in objets]

candidats = [0, 1, 2]  # A, B, C tous admissibles, mais A est le plus intéressant
T = 0.10
N = 100_000

rng = random.Random(101)
compteur = Counter()
for _ in range(N):
    i = choisir_softmax(candidats, densites, T, rng)
    compteur[i] += 1

noms = cours_3["noms"]
attendu = [0.5350, 0.2325, 0.2325]
for idx, i in enumerate(candidats):
    freq = compteur[i] / N
    print(f"{noms[i]} : fréquence observée = {freq:.4f}  "
          f"(attendu ≈ {attendu[idx]:.4f})")