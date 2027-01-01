alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

message = input("Message (MAJUSCULES, sans espace) :")
D = int(input("Clé : "))


chiffre = ""
for lettre in message :
    for E in range(26):
        if alphabet[E] == lettre:
            S = (E + D) % 26
            chiffre = chiffre + alphabet[S]


print("Chffré :", chiffre)

dechiffre = ""
for lettre in chiffre:
    for S in range(26):
        if alphabet[S] == lettre:
            E = (S - D) % 26
            dechiffre = dechiffre + alphabet[E]

print("Déchiffré :", dechiffre)


if message == dechiffre:
    print("Vérification OK !")
else: 
    print("Erreur !")