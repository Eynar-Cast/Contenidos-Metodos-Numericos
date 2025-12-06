
import numpy as np
import matplotlib.pyplot as plt

def interpolacion_lineal(x0, y0, x1, y1, x):
    if x0 == x1:
        raise ValueError("x0 y x1 no pueden ser iguales")
    pendiente = (y1 - y0) / (x1 - x0)
    return y0 + pendiente * (x - x0)

def interp_tramos(X, Y, x):
    # Buscar el intervalo correcto
    for i in range(len(X) - 1):
        if X[i] <= x <= X[i+1]:
            return interpolacion_lineal(X[i], Y[i], X[i+1], Y[i+1], x)
    raise ValueError("x fuera del intervalo de la tabla")

# Datos experimentales
X = [0.0, 1.0, 2.0, 3.0]
Y = [0.0, 0.9, 2.1, 3.0]

# Generar 100 puntos entre 0 y 3
xx = np.linspace(0, 3, 100)
yy = [interp_tramos(X, Y, t) for t in xx]

# Gráfica
plt.plot(X, Y, 'o', label="Datos experimentales")
plt.plot(xx, yy, label="Interpolación lineal")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Interpolación Lineal por Tramos")
plt.grid()
plt.legend()
plt.show()
