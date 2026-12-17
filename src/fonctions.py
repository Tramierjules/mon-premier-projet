# Fonctions du porte-monnaie


def demander_montant(message):
    """Demande un montant positif et recommence en cas d'erreur."""
    while True:
        texte = input(message).replace(",", ".")
        try:
            montant = float(texte)
            if 0 <= montant < 1000000000:
                return round(montant, 2)
        except ValueError:
            pass
        print("Erreur : entre un nombre positif (exemple : 2,50).")


def demander_nombre(message):
    """Demande un nombre entier positif."""
    while True:
        try:
            nombre = int(input(message))
            if nombre >= 0:
                return nombre
        except ValueError:
            pass
        print("Erreur : entre un nombre entier (exemple : 3).")


def compter_porte_monnaie():
    """Additionne les montants saisis."""
    nombre = demander_nombre("Combien de montants veux-tu entrer ? ")
    total = 0
    for i in range(nombre):
        total = total + demander_montant("Montant " + str(i + 1) + " : ")
    return round(total, 2)


def charger_solde():
    """Lit le solde enregistre, ou renvoie None s'il n'y en a pas."""
    try:
        with open("solde.txt") as fichier:
            return float(fichier.read())
    except (FileNotFoundError, ValueError):
        return None


def sauvegarder_solde(solde):
    """Enregistre le solde du compte."""
    with open("solde.txt", "w") as fichier:
        fichier.write(str(solde))