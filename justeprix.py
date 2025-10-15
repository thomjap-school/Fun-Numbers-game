import random
import time


def juste_prix():
    prix = random.randint(1, 99999)
    essaie = int(input("Nombre d'essaie que vous voulez avoir ? "))
    for k in range(essaie):
        choix = int(input("Votre Choix ? "))
        if choix == prix:
            return f"Correct en {k} essaie"
        elif choix > prix:
            print("-")
            time.sleep(1)
        elif choix < prix:
            print("+")
            time.sleep(1)
        else:
            print("ceci n'est pas un int (dorénavant vous perdez 1 essaie)")
    return f"Tu as raté, c'était {prix}"


juste_prix()
