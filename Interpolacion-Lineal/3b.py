def interpolacion_lineal(x0, y0, x1, y1, x):
    # Evitar división por cero
    if x0 == x1:
        raise ValueError("x0 y x1 no pueden ser iguales")

    # Pendiente de la recta
    pendiente = (y1 - y0) / (x1 - x0)

    # Fórmula de interpolación lineal
    y = y0 + pendiente * (x - x0)

    return y


# Datos del ejercicio
x0, y0 = 1.0, 1.8
x1, y1 = 4.0, 3.2
x  = 2.5
valor_real = 2.05

# Interpolación
y_interpolado = interpolacion_lineal(x0, y0, x1, y1, x)

# Errores
error_absoluto = abs(y_interpolado - valor_real)
error_relativo = (error_absoluto / valor_real) * 100

print("Valor interpolado:", y_interpolado)
print("Error absoluto:", error_absoluto)
print("Error relativo (%):", error_relativo)
