def interpolacion_lineal(x0, y0, x1, y1, x):
    # Verifica que x0 y x1 no sean iguales (evita división por cero)
    if x0 == x1:
        raise ValueError("x0 y x1 no pueden ser iguales")

    # Calcula la pendiente de la recta entre los puntos
    pendiente = (y1 - y0) / (x1 - x0)

    # Aplica la fórmula de interpolación lineal: y = y0 + m*(x - x0)
    y = y0 + pendiente * (x - x0)

    # Devuelve el valor interpolado
    return y

def interp_tramos(X, Y, x):
    # Recorre los intervalos para encontrar el tramo correcto
    for i in range(len(X) - 1):
        if X[i] <= x <= X[i+1]:
            return interpolacion_lineal(X[i], Y[i], X[i+1], Y[i+1], x)

    # Si x está fuera del rango
    raise ValueError("x fuera del intervalo [0,3]")
# Datos del ejercicio
X = [0.0, 1.0, 2.0, 3.0]
Y = [0.0, 0.9, 2.1, 3.0]

print(interp_tramos(X, Y, 1.7))
