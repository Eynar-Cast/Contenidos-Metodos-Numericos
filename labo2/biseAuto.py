import numpy as np

# ================================
# Cambia solo esta función
# ================================
def f(x):
    return np.exp(-x) - x   # Ejemplo, cambia a cualquier función


# ================================
# Método de Bisección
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


# ================================
# Buscar intervalos automáticamente
# ================================
def buscar_intervalos(xmin=-10, xmax=10, paso=0.5):
    intervalos = []
    x = xmin
    while x < xmax:
        x_sig = x + paso
        try:
            if f(x) * f(x_sig) < 0:  # Cambio de signo → raíz
                intervalos.append((x, x_sig))
        except:
            pass
        x = x_sig
    return intervalos


# ================================
# Programa principal
# ================================
def main():
    print("=== MÉTODO DE BISECCIÓN AUTOMÁTICO ===\n")
    print("Función actual:", f.__name__, "\n")
    
    # Buscar intervalos
    intervalos = buscar_intervalos()
    if not intervalos:
        print("No se encontraron intervalos válidos. Ajusta rango o paso.")
        return
    
    print("Intervalos encontrados donde puede haber raíces:")
    for i, (a, b) in enumerate(intervalos, 1):
        print(f" {i}. ({a}, {b})  => f(a)={f(a):.6f}, f(b)={f(b):.6f}")
    
    print("\nAplicando Bisección a cada intervalo:\n")
    for i, (a, b) in enumerate(intervalos, 1):
        raiz = biseccion(a, b)
        print(f"Intervalo {i}: ({a}, {b}) → Raíz ≈ {raiz:.8f}")

if __name__ == "__main__":
    main()
