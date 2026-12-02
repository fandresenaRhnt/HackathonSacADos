#test rapide des fonctions du solveur, mais pas de test exhaustif, juste pour voir si ca tourne
import random
from sacados.solveur import valider, tentative, solveur_budget

OBJETS = [(4, 7), (3, 5), (3, 5)]  # A, B, C
K, V = 6, 10


def test_valider():
    assert valider(OBJETS, K, V, [0, 1]) is False   # {A,B} : poids 7 > 6
    assert valider(OBJETS, K, V, [0]) is False      # {A}   : valeur 7 < 10
    assert valider(OBJETS, K, V, [1, 2]) is True    # {B,C} : poids 6, valeur 10
    assert valider(OBJETS, K, V, [0, 0]) is False   # doublon
    print("valider : OK")


def test_tentative():
    # Avec plusieurs graines, on doit voir alterner succès et échecs
    for graine in range(1, 11):
        rng = random.Random(graine)
        resultat = tentative(OBJETS, K, V, rng)
        print(f"graine={graine} -> {resultat}")


def test_solveur_budget():
    rng = random.Random(101)
    reponse, temoin = solveur_budget(OBJETS, K, V, rng, budget=300)
    print("solveur_budget sur cours_3 :", reponse, temoin)


if __name__ == "__main__":
    test_valider()
    test_tentative()
    test_solveur_budget()