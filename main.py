from fonctions import compter_porte_monnaie, demander_montant

total = compter_porte_monnaie()
print(f"Tu as {total:.2f} euros dans ton porte-monnaie.")

solde = demander_montant("Combien as-tu deja sur ton compte ? ")
reponse = input("Veux-tu mettre de l'argent sur ton compte ? (o/n) ").lower()

if reponse == "o":
    depot = demander_montant("Combien ? ")
    if depot <= total:
        total = round(total - depot, 2)
        solde = round(solde + depot, 2)
    else:
        print("Tu n'as pas assez dans ton porte-monnaie.")

print(f"Porte-monnaie : {total:.2f} euros")
print(f"Compte : {solde:.2f} euros")