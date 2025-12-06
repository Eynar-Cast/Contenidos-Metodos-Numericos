x_vals = [0, 1, 2]    
y_vals = [1, 3, 7]    

n = len(x_vals)
tabla = [[0 for j in range(n)] for i in range(n)]

for i in range(n):
    tabla[i][0] = y_vals[i]

for j in range(1, n):
    for i in range(n - j):
        tabla[i][j] = (tabla[i+1][j-1] - tabla[i][j-1]) / (x_vals[i+j] - x_vals[i])

print("Tabla de diferencias divididas:")
for fila in tabla:
    print(fila)


coef = [tabla[0][j] for j in range(n)]
print("polinomio:", coef)