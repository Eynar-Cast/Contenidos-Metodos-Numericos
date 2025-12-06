x_vals = [1, 2, 4]    # xi
y_vals = [2, 3, 5]    # yi


n = len(x_vals)


tabla = [ [y] for y in y_vals ]  


for i in range(n):
    tabla[i][0] = y_vals[i]

for j in range(1, n):
    for i in range(n - j):
        tabla[i][j] = (tabla[i+1][j-1] - tabla[i][j-1]) / (x_vals[i+j] - x_vals[i])

print("Tabla de diferencias divididas:")
for fila in tabla:
    print(fila)


coef = [fila[0] for fila in tabla]  
print("\nCoeficientes del polinomio:")
print(coef)


def polinomio_newton(x, x_vals, coef):
    n = len(coef)
    resultado = coef[0]
    producto = 1
    for i in range(1, n):
        producto *= (x - x_vals[i-1])
        resultado += coef[i] * producto
    return resultado


x_eval = 3
y_eval = polinomio_newton(x_eval, x_vals, coef)
print(f"\nValor interpolado en x = {x_eval}: y = {y_eval}")
