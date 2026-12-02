
import random


objets = [
    {"nom": "A", "poids": 4, "valeur": 7},
    {"nom": "B", "poids": 3, "valeur": 5},
    {"nom": "C", "poids": 3, "valeur": 5}
]

K = 6
V = 10


# FONCTION VALIDER

def valider(objets, K, V, indices):

    # Verifier les doublons
    if len(indices) != len(set(indices)):
        return False

    poids = 0
    valeur = 0

    for i in indices:

        # Verifier les indices
        if type(i) is not int or i < 0 or i >= len(objets):
            return False

        poids += objets[i]["poids"]
        valeur += objets[i]["valeur"]

    return poids <= K and valeur >= V


#FONCTION CHOISIR

def choisir(candidats):

    return random.choice(candidats)


# FONCTION TENTATIVE

def tentative(objets, K, V):

    indices = []
    poids_total = 0
    valeur_totale = 0

    while True:

        if valeur_totale >= V:
            if valider(objets, K, V, indices):
                return indices

        candidats = [
            i for i in range(len(objets))
            if i not in indices
            and poids_total + objets[i]["poids"] <= K
        ]

        if not candidats:
            return None

        i = choisir(candidats)

        indices.append(i)

        poids_total += objets[i]["poids"]
        valeur_totale += objets[i]["valeur"]


# TEST FONCTIONS

if __name__ == "__main__":

    print("TEST DE LA FONCTION VALIDER")

    print("A + B :", valider(objets, K, V, [0, 1]))
    print("A :", valider(objets, K, V, [0]))
    print("B + C :", valider(objets, K, V, [1, 2]))

    print("\nTEST DE LA FONCTION CHOISIR")

    random.seed(101)
    print("Objet choisi :", choisir([0, 1, 2]))

    print("\nTEST DE LA FONCTION TENTATIVE")

    random.seed(101)
    resultat = tentative(objets, K, V)

    if resultat is not None:
        noms = [objets[i]["nom"] for i in resultat]
        print("Solution trouvee :", noms)
    else:
        print("Aucune solution trouvee")
