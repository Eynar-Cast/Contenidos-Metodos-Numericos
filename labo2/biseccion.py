import numpy as np

def f(x):
    return np.exp(-x) - x

# Método de Bisección
def biseccion(a, b, tol=1e-6):
    if f(a) * f(b) >= 0:
        print("Error: f(a) y f(b) deben tener signos opuestos")
        return None

    for i in range(100):
        m = (a + b) / 2
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m

        if abs(f(m)) < tol:
            return m

    return m  # en caso de no converger dentro del límite de iteraciones

# Ejecución
print("Raíz aproximada:", biseccion(0, 1))
