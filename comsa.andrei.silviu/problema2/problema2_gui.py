import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

# Parametrii calculati pentru Comsa Andrei Silviu
X = 12
Y = 5


class GraficeApp:
    """Interfata grafica nativa Tkinter pentru vizualizarea graficelor din data.csv."""

    def __init__(self, root):
        self.root = root
        self.root.title("Tema de Parcurs Python - Problema 2 (Comsa Andrei Silviu - E07)")
        self.root.geometry("950x650")

        try:
            self.df = pd.read_csv("data.csv")
        except FileNotFoundError:
            messagebox.showerror(
                "Eroare fisier",
                "Fisierul data.csv nu a fost gasit in directorul curent!"
            )
            self.root.destroy()
            return

        # Bara de titlu si butoane de selectie grafic
        top_frame = ttk.Frame(self.root, padding=10)
        top_frame.pack(side=tk.TOP, fill=tk.X)

        ttk.Label(
            top_frame,
            text="Selectati graficul dorit (X = 12, Y = 5, X % 6 = 0):",
            font=("Segoe UI", 11, "bold")
        ).pack(side=tk.LEFT, padx=(0, 15))

        ttk.Button(
            top_frame,
            text="1. Toate valorile",
            command=self.plot_toate
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            top_frame,
            text=f"2. Primele {X} valori",
            command=self.plot_primele_x
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            top_frame,
            text=f"3. Ultimele {Y} valori (negru/rosu, cerc)",
            command=self.plot_ultimele_y
        ).pack(side=tk.LEFT, padx=5)

        # Zona de desenare Matplotlib integrata in Tkinter
        self.fig = Figure(figsize=(8.5, 5), dpi=100)
        self.ax = self.fig.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Bara de instrumente interactiva (Zoom, Pan, Save)
        toolbar = NavigationToolbar2Tk(self.canvas, self.root)
        toolbar.update()

        # Afisam implicit primul grafic la pornire
        self.plot_toate()

    def plot_toate(self):
        self.ax.clear()
        for col in ["Durata", "Puls", "MaxPuls", "Calorii"]:
            self.ax.plot(self.df.index, self.df[col], label=col)
        self.ax.set_title("Graficul 1: Toate valorile (Durata, Puls, MaxPuls, Calorii)")
        self.ax.set_xlabel("Index")
        self.ax.set_ylabel("Valori")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()

    def plot_primele_x(self):
        self.ax.clear()
        primele = self.df.head(X)
        for col in ["Durata", "Puls", "Calorii"]:
            self.ax.plot(primele.index, primele[col], label=col)
        self.ax.set_title(f"Graficul 2: Primele {X} valori (Durata, Puls, Calorii)")
        self.ax.set_xlabel("Index")
        self.ax.set_ylabel("Valori")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()

    def plot_ultimele_y(self):
        self.ax.clear()
        ultimele = self.df.tail(Y)
        # X % 6 == 0 -> culori negru ('black'), rosu ('red'), marker cerc ('o')
        self.ax.plot(ultimele.index, ultimele["Durata"], color="black", marker="o", label="Durata")
        self.ax.plot(ultimele.index, ultimele["Puls"], color="red", marker="o", label="Puls")
        self.ax.set_title(f"Graficul 3: Ultimele {Y} valori (Durata si Puls)")
        self.ax.set_xlabel("Index")
        self.ax.set_ylabel("Valori")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = GraficeApp(root)
    root.mainloop()
