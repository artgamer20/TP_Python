# TAF 4 Une boutique propose à ses clients, une réduction de 15 % pour les montants d’achat supérieurs à 20 000 FCFA.
# Écrire un programme permettant de saisir le prix total HT et de calculer le montant TTC en
# prenant en compte la réduction et la TVA = 20 %.

prix_ht = float(input("Entrez le montant HT : "))

if prix_ht > 20000:
    reduction = prix_ht * 0.15
else:
    reduction = 0 

prix_apres_reduction = prix_ht - reduction
tva = prix_apres_reduction * 0.20
prix_ttc = prix_apres_reduction + tva

print("Réduction appliquée :", reduction, "FCFA")
print("Montant TTC à payer :", prix_ttc, "FCFA")
