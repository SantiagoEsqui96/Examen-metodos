#!/usr/bin/env python3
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

if __name__ == "__main__":
    print("=== Interpolación de Lagrange ===")
    n = int(input("Número de puntos de interpolación: "))

    x_nodes, y_nodes = [], []
    print("\nIntroduce los pares (x, y):")
    for i in range(n):
        x_val = float(input(f"  x[{i}] = "))
        y_val = float(input(f"  y[{i}] = "))
        x_nodes.append(x_val)
        y_nodes.append(y_val)

    x_nodes = np.array(x_nodes)
    y_nodes = np.array(y_nodes)

    print("\nIntroduce los valores de x a evaluar (separados por comas):")
    x_eval = [float(x.strip()) for x in input("  x_eval = ").split(",")]
    x_eval = np.array(x_eval)

    y_eval = lagrange_interpolation(x_nodes, y_nodes, x_eval)

    print("\n=== Resultados ===")
    for xi, yi in zip(x_eval, y_eval):
        print(f"f({xi}) ≈ {yi}")

    # Graficar y guardar
    x_plot = np.linspace(x_nodes.min(), x_nodes.max(), 400)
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
    plt.savefig("lagrange_result.png")

    print("\nGráfica guardada en 'lagrange_result.png'")
