import numpy as np

# ================================
# ✅ Cambia SOLO esta función
# ================================
def f(x):
    return np.exp(-x) - x   # Ejemplo, cámbiala libremente


# ==========================================
# ✅ No cambies nada de aquí hacia abajo
# ==========================================

def buscar_intervalos(xmin=-10, xmax=10, paso=0.5):
    intervalos = []
    x = xmin
    while x < xmax:
        x_sig = x + paso
        try:
            if f(x) * f(x_sig) < 0:  # Cambio de signo = raíz
                intervalos.append((x, x_sig))
        except:
            pass  # Evita errores si la función está indefinida en algún punto
        x = x_sig
    return intervalos

def main():
    print("=== BUSCADOR AUTOMÁTICO DE INTERVALOS ===")
    print(f"Función actual: f(x)")
    print("-----------------------------------------")
    intervalos = buscar_intervalos()

    if intervalos:
        print("Posibles intervalos donde hay raíces:")
        for a, b in intervalos:
            print(f" -> ({a}, {b})  porque f({a})={f(a):.6f} y f({b})={f(b):.6f}")
    else:
        print("No se encontraron intervalos. Prueba ajustar el rango o el paso.")

if __name__ == "__main__":
    main()
