import math
import random
import numpy as np
import matplotlib.pyplot as plt

# Partie D : Loi de Poisson (recherche de cle)
lam = float(input("Essais par seconde : "))
t = float(input("Duree (s) : "))

n_cesar = 26
n_aes = 2 ** 256

# Parametres mu = (lambda * t) / N
mu_c = lam * t / n_cesar
mu_a = lam * t / n_aes

# P(au moins 1 succes) = 1 - exp(-mu)
p_c = -math.expm1(-mu_c)
p_a = -math.expm1(-mu_a)

# Simulation rapide pour Cesar
essais = 1000
ok = 0
nb_tentatives = int(lam * t)
for _ in range(essais):
    cle = random.randrange(n_cesar)
    for _ in range(nb_tentatives):
        if random.randrange(n_cesar) == cle:
            ok += 1
            break

p_c_simu = ok / essais

print("Cesar theo :", round(p_c, 4), "| simu :", p_c_simu)
print("AES-256 theo :", p_a)

# Courbe de la loi de Poisson + repere Cesar
x = np.linspace(0, 5, 200)
y = 1 - np.exp(-x)

plt.figure(figsize=(8, 5))
plt.plot(x, y, label="1 - exp(-mu)")
if mu_c <= 5:
    plt.scatter([mu_c], [p_c], color="red", zorder=5, label="Cesar")

plt.xlabel("mu = lambda * t / N")
plt.ylabel("P(>= 1 succes)")
plt.title("Loi de Poisson")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("courbe_poisson.png", dpi=150)
print("Image sauvegardee : courbe_poisson.png")
