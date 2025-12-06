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
# Ejemplo de uso a)
