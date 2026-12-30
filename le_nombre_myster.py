nombre_secret = 37
essai= 1
while True :
    nombre = int(input(" ton nombre "))
    essai += 1
    if nombre < nombre_secret :
        print("trop petit")
    elif nombre > nombre_secret :
        print("trop grand")
    else:
        print("bravo, trouvè en " , essai ,"essais")
        break 