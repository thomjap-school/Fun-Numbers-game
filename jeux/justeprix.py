import random
import time
import sys


__author__ = "guerni_t"


def juste_prix(difficulty):
    '''
    Fonction permettant d'exécuter un juste prix
    '''
    print(f"Votre difficulté est comprise entre 1 à {difficulty}")
    time.sleep(1)
    prix = random.randint(1, difficulty)

    while True:
        try:
            essaie = int(input("Nombre d'essais que vous voulez avoir ? "))
            if essaie <= 0:
                print("Veuillez entrer un nombre d'essais positif.")
                continue
            break

        except ValueError:
            print("Ce n'est pas un nombre valide. Veuillez entrer un entier.")

    for k in range(essaie):
        try:
            choix = int(input(f"Essai {k + 1}/{essaie} - Votre choix ? "))

        except ValueError:
            print("Ce n'est pas un entier (vous perdez un essai)")
            continue

        if choix == prix:
            return f"\033[92mCorrect !\033[0m Trouvé en {k + 1} essais."

        elif choix > prix:
            print("-")

        elif choix < prix:
            print("+")

        time.sleep(1)

    return f"\033[91mTu as raté\033[0m, le juste prix était {prix}."


if __name__ == "__main__":
    try:
        print(juste_prix())
    except KeyboardInterrupt:
        print("\nInterruption détectée. Arrêt du programme.")
        sys.exit()
