import numpy as np

# ================================
# Cambia solo esta función
# ================================
def f(x):
    return x**2 - 4*x + 1   # Ejemplo, cambia libremente


# ================================
# Funciones de métodos numéricos
# ================================
def biseccion(a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        return None
    for _ in range(max_iter):
        m = (a + b) / 2
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
        if abs(f(m)) < tol:
            return m
    return (a + b)/2

def falsa_posicion(a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        return None
    for _ in range(max_iter):
        xr = b - f(b)*(a - b)/(f(a) - f(b))
        if f(a) * f(xr) < 0:
            b = xr
        else:
            a = xr
        if abs(f(xr)) < tol:
            return xr
    return xr

# ================================
# Buscar intervalos automáticamente
# ================================
def buscar_intervalos(xmin=-10, xmax=10, paso=0.5):
    intervalos = []
    x = xmin
    while x < xmax:
        x_sig = x + paso
        try:
            if f(x) * f(x_sig) < 0:
                intervalos.append((x, x_sig))
        except:
            pass
        x = x_sig
    return intervalos

# ================================
# Programa principal
# ================================
def main():
    print("=== BUSCADOR AUTOMÁTICO DE RAÍCES ===\n")
    print("Función actual:", f.__name__, "\n")
    
    # Buscar intervalos
    intervalos = buscar_intervalos()
    if not intervalos:
        print("No se encontraron intervalos válidos. Ajusta rango o paso.")
        return
    
    print("Intervalos encontrados donde puede haber raíces:")
    for i, (a, b) in enumerate(intervalos, 1):
        print(f" {i}. ({a}, {b})  => f(a)={f(a):.6f}, f(b)={f(b):.6f}")
    
    print("\nAplicando métodos a cada intervalo:\n")
    for i, (a, b) in enumerate(intervalos, 1):
        raiz_bis = biseccion(a, b)
        raiz_fp  = falsa_posicion(a, b)
        print(f"Intervalo {i}: ({a}, {b})")
        print(f"  - Bisección:       raíz ≈ {raiz_bis:.8f}")
        print(f"  - Falsa Posición:  raíz ≈ {raiz_fp:.8f}\n")

if __name__ == "__main__":
    main()
