import pandas as pd
import matplotlib.pyplot as plt

# Parametrii calculati pentru Comsa Andrei Silviu
X = 12
Y = 5

# Citirea fisierului CSV
df = pd.read_csv("data.csv")

# 1. Toate valorile pentru Durata, Puls, MaxPuls, Calorii
df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot()
plt.title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.grid(True)
plt.show()

# 2. Primele X=12 valori pentru Durata, Puls, Calorii
df.head(X)[["Durata", "Puls", "Calorii"]].plot()
plt.title(f"Primele {X} valori (Durata, Puls, Calorii)")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.grid(True)
plt.show()

# 3. Ultimele Y=5 valori pentru Durata si Puls
# Pentru X % 6 == 0: culori negru ('black'), rosu ('red'), marker cerc ('o')
ultimele_y = df.tail(Y)

plt.figure()
plt.plot(ultimele_y.index, ultimele_y["Durata"], color="black", marker="o", label="Durata")
plt.plot(ultimele_y.index, ultimele_y["Puls"], color="red", marker="o", label="Puls")
plt.title(f"Ultimele {Y} valori (Durata si Puls)")
plt.xlabel("Index")
plt.ylabel("Valori")
plt.legend()
plt.grid(True)
plt.show()
