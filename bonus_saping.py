hauteur = int(input(" hauteur "))

for i in range(1, hauteur + 1):
    espace = hauteur - i
    print(" " * espace + "*" * (i * 2 - 1))