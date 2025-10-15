import random
import sys

def leboncompte():
    nombre = random.randint(1, 999)
    lst = [random.randint(1, 10) for _ in range(3)] + [random.randint(11, 99) for _ in range(2)]

    print(f"Objectif : atteindre {nombre} avec ces nombres : {lst}")

    while len(lst) > 1:
        print(f"\nNombres disponibles : {lst}")

        operation = input("Choisissez une opération (+, -, *, /) : ")
        if operation not in ['+', '-', '*', '/']:
            print("Opération invalide.")

        try:
            choix_1 = int(input("Premier nombre (1 - {}): ".format(len(lst))))
            choix_2 = int(input("Deuxième nombre (1 - {}): ".format(len(lst))))
        except ValueError:
            print("Entrée invalide.")
            continue

        if choix_1 == choix_2 or not (1 <= choix_1 <= len(lst)) or not (1 <= choix_2 <= len(lst)):
            print("Choix invalides.")
            continue

        a = lst.pop(max(choix_1, choix_2) - 1)
        b = lst.pop(min(choix_1, choix_2) - 1)

        if operation == "+":
            app = addition(a, b)
        elif operation == "-":
            app = soustraction(a, b)
        elif operation == "*":
            app = multiplier(a, b)
        elif operation == "/":
            app = division(a, b)
        else:
            print("Opération invalide.")
            lst.append(a)
            lst.append(b)
            continue

        lst.append(app)
        print(f"Résultat ajouté : {app}")

    if round(lst[0]) == nombre:
        return("🎉 Bravo, c'est le bon compte !")
    else:
        return(f"Dommage, tu étais à {abs(lst[0] - nombre)} du bon compte ({nombre}).")

def addition(a: int, b: int) -> int:
    return a + b

def soustraction(a: int, b: int) -> int:
    return a - b

def multiplier(a: int, b: int) -> int:
    return a * b

def division(a: int, b: int):
    if b == 0:
        print("Division impossible par 0.")
        return a
    return a / b

if __name__ == "__main__":
    try:
        print(leboncompte())
    except KeyboardInterrupt:
        print("\nInterruption détectée. Arrêt du programme.")
        sys.exit()
