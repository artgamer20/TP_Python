# TAF 2
# Écrire un programme qui permet d'afficher si un nombre entier saisi au clavier est pair ou impair.

n = int(input("Entrez un nombre entier : "))
if n % 2 == 0: # verifie si le reste de la division == 0 
    print("Le nombre est pair.")
else:
    print("Le nombre est impair.")
