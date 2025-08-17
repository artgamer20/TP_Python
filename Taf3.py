#TAF 3
#Écrire un programme qui permet d’évaluer une note saisie au clavier: si la note est supérieure ou égal à 10 alors il affiche validé, sinon il affiche non validé
#NB : la note est comprise entre 0 et 20.

note = float(input("Entrez la note (entre 0 et 20) : "))
if 0 <= note <= 20: #verifie si la note saisie est entre 0 et 20
    if note >= 10:
        print("Validé")
    else:
        print("Non validé")
else:
    print("Note invalide. Elle doit être entre 0 et 20.")
