#!/usr/bin/env python3
import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

def lagrange_interpolation(x_nodes, y_nodes, x_eval):
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    x_eval = np.asarray(x_eval, dtype=float)
    n = x_nodes.size
    result = np.zeros_like(x_eval, dtype=float)

    for i in range(n):
        li = np.ones_like(x_eval, dtype=float)
        for j in range(n):
            if j == i:
                continue
            li *= (x_eval - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * li
    return result

def calcular():
    try:
        # Leer nodos
        x_nodes = [float(x) for x in entry_x.get().split(",")]
        y_nodes = [float(y) for y in entry_y.get().split(",")]
        if len(x_nodes) != len(y_nodes):
            messagebox.showerror("Error", "Las listas X e Y deben tener el mismo tamaño.")
            return

        # Leer puntos a evaluar
        x_eval = [float(x) for x in entry_eval.get().split(",")]

        # Calcular interpolación
        y_eval = lagrange_interpolation(x_nodes, y_nodes, x_eval)

        # Mostrar resultados
        resultados = "\n".join([f"f({xi}) ≈ {yi}" for xi, yi in zip(x_eval, y_eval)])
        messagebox.showinfo("Resultados", resultados)

        # Graficar
        x_plot = np.linspace(min(x_nodes), max(x_nodes), 400)
        y_plot = lagrange_interpolation(x_nodes, y_nodes, x_plot)

        plt.figure(figsize=(8, 5))
        plt.plot(x_plot, y_plot, label='Polinomio interpolado')
        plt.scatter(x_nodes, y_nodes, color='red', label='Datos')
        plt.scatter(x_eval, y_eval, color='blue', marker='x', s=80, label='Evaluaciones')
        plt.grid(True)
        plt.xlabel('X')
        plt.ylabel('f(x)')
        plt.title('Interpolación de Lagrange')
        plt.legend(loc='best')
        plt.tight_layout()
        plt.show()

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un problema: {e}")

# --- Interfaz gráfica ---
root = tk.Tk()
root.title("Interpolación de Lagrange")

tk.Label(root, text="Valores de X (separados por comas):").pack()
entry_x = tk.Entry(root, width=40)
entry_x.pack()

tk.Label(root, text="Valores de Y (separados por comas):").pack()
entry_y = tk.Entry(root, width=40)
entry_y.pack()

tk.Label(root, text="Valores de X a evaluar (separados por comas):").pack()
entry_eval = tk.Entry(root, width=40)
entry_eval.pack()

tk.Button(root, text="Calcular", command=calcular).pack(pady=10)

root.mainloop()
