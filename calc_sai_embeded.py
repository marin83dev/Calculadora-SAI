# Calculadora SAI corregida
# Organización por funciones, validación de entradas y menú profesional

# ======================= UTILIDADES =======================

def pedir_float(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Entrada no válida. Debes introducir un número.")

def pedir_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Entrada no válida. Debes introducir un número entero.")

# ======================= CÁLCULOS =======================

def calcular_va_por_V_I():
    V = pedir_float("Voltaje (V): ")
    I = pedir_float("Corriente (A): ")
    fp = pedir_float("Factor de potencia (0.6 - 1): ")
    W = V * I
    VA = W / fp
    print(f"\nVA calculado: {VA:.2f} VA\n")
    VA = VA*1.16
    print(f"\nVA calculado: {VA:.2f} VA\n")    


def calcular_va_por_W_fp():
    W = pedir_float("Potencia (W): ")
    fp = pedir_float("Factor de potencia (1.4 recomendado): ")
    VA = W * fp
    print(f"\nVA calculado: {VA:.2f} VA\n")


def calcular_VA_dispositivo():
    print("Elige método: \n1. Voltaje e Intensidad\n2. Potencia en W")
    opcion = input("Opción: ")

    if opcion == "1":
        V = pedir_float("Voltaje (V): ")
        I = pedir_float("Corriente (A): ")
        fp = pedir_float("Factor de potencia: ")
        W = V * I
        return W / fp

    elif opcion == "2":
        W = pedir_float("Potencia (W): ")
        fp = pedir_float("Factor de potencia: ")
        return W / fp

    else:
        print("Opción no válida, ignorando equipo.")
        return 0


def calcular_va_total():
    n = pedir_int("Número de dispositivos: ")
    total = 0
    for i in range(1, n + 1):
        print(f"\n--- Dispositivo {i} ---")
        VA = calcular_VA_dispositivo()
        print(f"VA del dispositivo {i}: {VA:.2f} VA")
        total += VA
    print(f"\nVA total necesario: {total:.2f} VA\n")
    return total


def calcular_vai_recomendado(VA_total=None):
    if VA_total is None:
        print("¿Conoces el VA? 1 = Sí, 2 = No")
        op = input("Opción: ")

        if op == "1":
            VA_total = pedir_float("Introduce VA: ")
        else:
            print("Introduce V, A y factor de potencia:")
            V = pedir_float("Voltaje (V): ")
            I = pedir_float("Corriente (A): ")
            fp = pedir_float("Factor de potencia: ")
            W = V * I
            VA_total = W / fp

    recomendado = VA_total * 1.16
    print(f"\nVA recomendado (VAi): {recomendado:.2f} VA\n")
    return recomendado


def calcular_vai_desde_VA():
    VA = pedir_float("Introduce VA: ")
    VAi = VA * 1.16
    print(f"\nVAi recomendado: {VAi:.2f} VA\n")


def calcular_W_desde_VAi():
    VAi = pedir_float("Introduce VAi: ")
    fp = pedir_float("Factor de potencia: ")
    VA = VAi / 1.16
    W = VA * fp
    print(f"\nVA ≈ {VA:.2f} VA")
    print(f"W ≈ {W:.2f} W\n")


def autonomia_proporcional(VA_total=None):
    print("\n=== Autonomía proporcional ===")
    if VA_total is None:
        VA_total = pedir_float("Carga conectada (VA): ")
    Tnom = pedir_float("Autonomía nominal a plena carga (min): ")
    Cap = pedir_float("Capacidad nominal del SAI (VA): ")
    autonomia = Tnom * (Cap / VA_total)
    print(f"Autonomía proporcional: {autonomia:.2f} minutos\n")


def autonomia_baterias_directo():
    print("\n=== Autonomía con varias baterías (ejemplo directo) ===")
    n = pedir_int("Número de baterías: ")
    V = pedir_float("Voltaje de cada batería (V): ")
    Ah = pedir_float("Capacidad de cada batería (Ah): ")
    fp = pedir_float("Factor de potencia de la batería: ")
    VA_carga = pedir_float("Carga conectada (VA): ")

    energia_total = n * V * Ah * fp
    autonomia = (energia_total / VA_carga) * 60
    print(f"\nAutonomía aproximada con todas las baterías: {autonomia:.2f} minutos\n")

# ======================= MENÚ PRINCIPAL =======================

def menu():
    while True:
        print("""
================ Calculadora SAI ================
1. Calcular VA con Voltaje y Corriente
2. Calcular VA con W y factor de potencia
3. Calcular VA total para varios equipos
4. Calcular VAi recomendado
5. Autonomías (proporcional y por baterías)
6. Calcular W desde VAi
7. Calcular VAi desde VA
8. Autonomía con baterías (directo)
9. Salir
=================================================
""")
        opcion = pedir_int("Elige una opción: ")

        if opcion == 1:
            calcular_va_por_V_I()

        elif opcion == 2:
            calcular_va_por_W_fp()

        elif opcion == 3:
            calcular_va_total()

        elif opcion == 4:
            calcular_vai_recomendado()

        elif opcion == 5:
            print("\n--- Autonomía proporcional ---")
            if input("¿Usar carga conectada para proporción? (s/n): ").lower() == 's':
                autonomia_proporcional()
            else:
                VA_total = calcular_va_total()
                autonomia_proporcional(VA_total)

            if input("¿Calcular autonomía con baterías? (s/n): ").lower() == 's':
                if 'VA_total' not in locals():
                    VA_total = calcular_va_total()
                autonomia_baterias_directo()  # usar valores directos

        elif opcion == 6:
            calcular_W_desde_VAi()

        elif opcion == 7:
            calcular_vai_desde_VA()

        elif opcion == 8:
            autonomia_baterias_directo()

        elif opcion == 9:
            print("Saliendo... BYE!")
            break

        else:
            print("Opción no válida.")


# ======================= EJECUCIÓN =======================
if __name__ == "__main__":
    menu()