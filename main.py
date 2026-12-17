# Porte-monnaie - etape 1 : additionner des montants
nombre = int(input("Combien de montants veux-tu entrer ? "))
total = 0
for i in range(nombre):
    montant = float(input("Montant " + str(i + 1) + " : "))
    total = total + montant
print("Tu as", round(total, 2), "euros")
