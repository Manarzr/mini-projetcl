def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Erreur : division par zéro"
    return a / b

def moyenne(liste):
    return sum(liste) / len(liste)

def maximum(liste):
    return max(liste)

def minimum(liste):
    return min(liste)

def afficher_menu():
    print("\n===== MINI CALCULATRICE & STATS =====")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Moyenne")
    print("6. Maximum")
    print("7. Minimum")
    print("0. Quitter")

def main():
    while True:
        afficher_menu()
        choix = input("Choisissez une option : ")

        if choix == "0":
            print("Au revoir !")
            break

        elif choix in ["1", "2", "3", "4"]:
            a = float(input("Entrez le premier nombre : "))
            b = float(input("Entrez le deuxième nombre : "))

            if choix == "1":
                print("Résultat :", addition(a, b))
            elif choix == "2":
                print("Résultat :", soustraction(a, b))
            elif choix == "3":
                print("Résultat :", multiplication(a, b))
            elif choix == "4":
                print("Résultat :", division(a, b))

        elif choix in ["5", "6", "7"]:
            nombres = input("Entrez des nombres séparés par des espaces : ")
            liste = list(map(float, nombres.split()))

            if choix == "5":
                print("Moyenne :", moyenne(liste))
            elif choix == "6":
                print("Maximum :", maximum(liste))
            elif choix == "7":
                print("Minimum :", minimum(liste))

        else:
            print("Option invalide, réessayez.")

if __name__ == "__main__":
    main()
    
print("Bienvenue dans la mini-calculatrice de Manar !")
