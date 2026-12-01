
import random

# DONNEES DU PROBLEME : COURS_3

objets = [
    {"nom": "A", "poids": 4, "valeur": 7},
    {"nom": "B", "poids": 3, "valeur": 5},
    {"nom": "C", "poids": 3, "valeur": 5}
]

K = 6
V = 10


# QUESTION 1 : CALCULS A LA MAIN

def afficher_combinaison(indices):
    poids = sum(objets[i]["poids"] for i in indices)
    valeur = sum(objets[i]["valeur"] for i in indices)

    valide = poids <= K and valeur >= V

    noms = [objets[i]["nom"] for i in indices]

    print("Combinaison :", noms)
    print("Poids :", poids)
    print("Valeur :", valeur)
    print("Verdict :", "VALIDE" if valide else "INVALIDE")
    print("----------------------------")


print("QUESTION 1 : COMBINAISONS")

afficher_combinaison([0, 1])  # A + B
afficher_combinaison([0])     # A
afficher_combinaison([1, 2])  # B + C


# Probabilite theorique
probabilite = 2 / 3 * 100

print("Probabilite theorique :", round(probabilite, 2), "%")


# QUESTION 2 : FONCTION VALIDER

def valider(objets, K, V, indices):

    # Verifier les doublons
    if len(indices) != len(set(indices)):
        return False

    poids = 0
    valeur = 0

    # Verifier les indices et calculer les totaux
    for i in indices:

        if not isinstance(i, int) or i < 0 or i >= len(objets):
            return False

        poids += objets[i]["poids"]
        valeur += objets[i]["valeur"]

    # Verifier les deux contraintes
    return poids <= K and valeur >= V


print("\nQUESTION 2 : VALIDATION")

print("A + B :", valider(objets, K, V, [0, 1]))
print("A :", valider(objets, K, V, [0]))
print("B + C :", valider(objets, K, V, [1, 2]))



# QUESTION 2 : FONCTION CHOISIR

def choisir(candidats):
    return random.choice(candidats)


# QUESTION 3 : FONCTION TENTATIVE

def tentative(objets, K, V):

    # Sac vide au depart
    indices = []
    poids_total = 0
    valeur_totale = 0

    while True:

        # Tester si la cible est atteinte
        if valeur_totale >= V:

            if valider(objets, K, V, indices):
                return indices

        # Chercher les objets encore admissibles
        candidats = [
            i for i in range(len(objets)
            )
            if i not in indices
            and poids_total + objets[i]["poids"] <= K
        ]

        # Aucun objet disponible
        if not candidats:
            return None

        # Tirer un objet uniformement
        i = choisir(candidats)

        # Ajouter l'objet au sac
        indices.append(i)

        poids_total += objets[i]["poids"]
        valeur_totale += objets[i]["valeur"]


print("\nQUESTION 3 : UNE TENTATIVE")

random.seed(101)

resultat = tentative(objets, K, V)

print("Resultat :", resultat)

if resultat is not None:
    noms = [objets[i]["nom"] for i in resultat]
    print("Objets selectionnes :", noms)
else:
    print("Aucune solution trouvee dans cette tentative")


# PREMIER CONTROLE : MESURE DU TAUX DE SUCCES

def mesurer(objets, K, V, graine, nombre=300):

    random.seed(graine)

    succes = 0

    for _ in range(nombre):

        resultat = tentative(objets, K, V)

        if resultat is not None:
            succes += 1

    taux = succes / nombre * 100

    print("Graine :", graine)
    print("Succes :", succes)
    print("Tentatives :", nombre)
    print("Taux de succes :", round(taux, 2), "%")
    print("----------------------------")


print("\nPREMIER CONTROLE : COURS_3")

for graine in [101, 202, 303]:
    mesurer(objets, K, V, graine, 300)



# SOLVEUR A BUDGET

def solveur_budget(objets, K, V, budget):

    for _ in range(budget):

        resultat = tentative(objets, K, V)

        if resultat is not None:
            return "OUI", resultat

    return "INCONNU", None



# TEST IMPOSSIBLE_3 : V = 11

print("\nTEST IMPOSSIBLE_3")

resultat = solveur_budget(objets, K, 11, 100)

print("Verdict :", resultat[0])
print("Solution :", resultat[1])
