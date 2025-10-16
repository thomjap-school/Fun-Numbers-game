import comptebon
import justeprix
import sys
import time


__author__ = "guerni_t"


if __name__ == "__main__":
    try:
        print("Choississez votre jeux.")

        try:
            option = int(input("1 = Le compte est bon / 2 = le Juste prix. "))
            while True:
                difficult = input("La difficulté ? (facile, moyen, "
                                  "difficile). ")
                if difficult == "facile":
                    hard = 200
                    break
                elif difficult == "moyen":
                    hard = 1000
                    break
                elif difficult == "difficile":
                    hard = 9999
                    break
                else:
                    print("erreur de frappe ? Veuillez réessayer")
                    time.sleep(1)

        except ValueError:
            print("Ce n'est pas un int.")

        while True:
            if option == 1:
                print(comptebon.leboncompte(hard))
                break

            elif option == 2:
                print(justeprix.juste_prix(hard))
                break

            else:
                print("C'est pas compris entre 1 et 2")

    except KeyboardInterrupt:
        print("\nInterruption détectée. Arrêt du programme.")
        sys.exit()
