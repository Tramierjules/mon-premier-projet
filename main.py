from fonctions import compter_porte_monnaie, demander_montant, charger_solde, sauvegarder_solde

total = compter_porte_monnaie()
solde = charger_solde()
if solde is None:
    solde = demander_montant("Combien as-tu deja sur ton compte ? ")
    sauvegarder_solde(solde)

while True:
    print(f"\nPorte-monnaie : {total:.2f} euros | Compte : {solde:.2f} euros")
    print("1. Mettre de l'argent sur le compte")
    print("2. Recompter le porte-monnaie")
    print("3. Quitter")
    choix = input("Ton choix : ")

    if choix == "1":
        depot = demander_montant("Combien ? ")
        if depot <= total:
            total = round(total - depot, 2)
            solde = round(solde + depot, 2)
            sauvegarder_solde(solde)
        else:
            print("Tu n'as pas assez dans ton porte-monnaie.")
    elif choix == "2":
        total = compter_porte_monnaie()
    elif choix == "3":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")