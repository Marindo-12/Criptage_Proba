import math

# Partie D : Loi de Poisson

def probabilite_succes(lam, N):
    """Calcule la probabilite d'obtenir au moins un succes."""
    return -math.expm1(-lam / N)


def calculer_probabilites(lam):
    # Nombre de cles possibles
    N_cesar = 26
    N_aes = 2 ** 256

    p_cesar = probabilite_succes(lam, N_cesar)
    p_aes = probabilite_succes(lam, N_aes)

    return p_cesar, p_aes


def main():
    try:
        lam = float(input("Donner le nombre de tentatives par seconde : "))

        if lam <= 0 or not math.isfinite(lam):
            print("Veuillez entrer un nombre positif.")
            return

        p_cesar, p_aes = calculer_probabilites(lam)

        print("\nResultats :")
        print("Probabilite pour Cesar :", p_cesar)
        print("Probabilite pour AES-256 :", p_aes)

    except ValueError:
        print("Veuillez entrer une valeur numerique valide.")


if __name__ == "__main__":
    main()
