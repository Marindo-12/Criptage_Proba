import math
import random # biblio pour generer les cles aleatoirements
import matplotlib.pyplot as plt # biblio des graphes visuels

n = 128 # taill du cle 128 bit
N = 10000 # nombre de cles (nombre de test)

# 1) Generer les cles et compter les 1

def gen_cle(n):
  return [random.randint(0, 1) for _ in range(n)]

result = [sum(gen_cle(n)) for _ in range(N)]

# 2) Comparer avec la theorie

moyen = sum(result) / N
variance = sum((x - moyen) ** 2 for x in result) / N
print("Moyenne : ", moyen, " -- theorie : ", n/2)
print("Variance : ", variance, " -- theorie : ", n / 4)

# 3) Les trois distributions

# Parametre de loi normale

mu = n/2 
sigma = math.sqrt(n/4) 
k=list(range(n+1))

# Distribution experimentaale

simul = [result.count(i) / N for i in k]

# Distribution theorique Binomiale

binomiale = [math.comb(n,i) / 2**n for i in k]

# Distribution theorique Normale

normale = [math.exp(-((i - mu) ** 2) / (2*sigma**2)) / (sigma * math.sqrt(2*math.pi)) for i in k] 

#Representation graphque

plt.bar(k, simul, label="Simulation", alpha=0.5)
plt.plot(k, binomiale, "o", markersize=3, label="Binomiale")
plt.plot(k, normale, label="Normale")
plt.xlim(40, 90)
plt.xlabel("Nombre de bits egaux 1")
plt.ylabel("Probabilite")
plt.legend()
plt.show()