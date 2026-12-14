import pandas as pd
import matplotlib.pyplot as plt

# Parametri personali (Comsa Andrei-Silviu, Echipa E07):
# X = 13 (Andrei-Silviu = 6 + 1 + 6)
# Y = 5  (Comsa = 5)
# X % 6 = 1 -> culori: albastru (blue), galben (yellow), marker: triunghi in sus ('^')
X = 13
Y = 5

df = pd.read_csv("data.csv")

# Graficul 1: toate valorile (pentru toate coloanele: Durata, Puls, MaxPuls, Calorii)
df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(
    title="Graficul 1: Toate valorile (Durata, Puls, MaxPuls, Calorii)"
)
plt.xlabel("Index")
plt.ylabel("Valori")
plt.grid(True)
plt.show()

# Graficul 2: primele X valori (X = 13) pentru coloanele Durata, Puls, Calorii
df[["Durata", "Puls", "Calorii"]].head(X).plot(
    title=f"Graficul 2: Primele {X} valori (Durata, Puls, Calorii)"
)
plt.xlabel("Index")
plt.ylabel("Valori")
plt.grid(True)
plt.show()

# Graficul 3: ultimele Y valori (Y = 5) doar pentru coloanele Durata si Puls
# Regula X % 6 == 1: culori albastru ('blue') si galben ('yellow'), marker triunghi in sus ('^')
ultimele = df.tail(Y)
plt.figure(figsize=(8, 5))
plt.plot(ultimele.index, ultimele["Durata"], color="blue", marker="^", label="Durata")
plt.plot(ultimele.index, ultimele["Puls"], color="yellow", marker="^", label="Puls")
plt.title(f"Graficul 3: Ultimele {Y} valori (Durata si Puls)")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.legend()
plt.grid(True)
plt.show()
