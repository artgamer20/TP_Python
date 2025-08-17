#TAF 5 Écrire un programme qui demande l'âge d'un enfant et affiche sa catégorie, selon la répartition

# TAF 5 : Déterminer la catégorie d’un enfant selon son âge
age = int(input("Entrez l'âge de l'enfant : "))

if 6 <= age <= 7:
    print("Catégorie : POUSSIN")
elif 8 <= age <= 9:
    print("Catégorie : PUPILLE")
elif 10 <= age <= 11: 
    print("Catégorie : MINIME")
elif age >= 12:
    print("Catégorie : CADET")
else:
    print("Âge en dehors des catégories définies.")
