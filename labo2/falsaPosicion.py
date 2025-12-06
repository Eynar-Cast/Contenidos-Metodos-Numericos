import numpy as np

def f(x):
    return x**3 - 4*x + 1

def falsa_posicion(a, b, tol=1e-6):
    if f(a) * f(b) >= 0:
        print("Error: f(a) y f(b) deben tener signos opuestos")
        return None

    for i in range(100):
        xr = b - f(b) * (a - b) / (f(a) - f(b))

        if f(a) * f(xr) < 0:
            b = xr
        else:
            a = xr

        if abs(f(xr)) < tol:
            return xr

    return xr  # Si no converge en 100 iteraciones

print("Raíz aproximada:", falsa_posicion(0, 1))

