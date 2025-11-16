eleccion = 0
while eleccion != 6:
    eleccion = int(input("\n1. Calculo VA con V y A \n2. Calculo VA con W y fp \n3. Calculo VA total SAI \n4. Calculo VAi recomendado \n5. Autonomia proporcional o baterias \n6. Salir \nQue problema quieres solucionar: "))

    if eleccion == 1:
        V = float(input("Que voltaje tenemos: "))
        I = float(input("Cuanta intensisdad hay: "))
        resultado = V*I*1.4
        print(resultado)
    
    elif eleccion == 2:
        W = float(input("Cuantos W tenemos: "))
        resultado = W / 1.4
        print(resultado)
#Calcular VA total de diversos dispositivos    
    elif eleccion == 3:
        dispositivos = int(input("Cuantos dispositivos hay: "))
        contador_disp = 0
        total_va = 0  # acumulador

        while contador_disp < dispositivos:
            print(f"\nDispositivo {contador_disp + 1}:")
            
            # Pedimos si conocemos voltaje y corriente o W
            opcion = input("Quieres introducir (1) Voltaje y Corriente o (2) Potencia en W? ")

            if opcion == "1":
                voltaje = float(input("Voltaje (V): "))
                corriente = float(input("Corriente (A): "))
                fp = float(input("Factor de potencia: "))
                va = voltaje * corriente * fp
            elif opcion == "2":
                w = float(input("Potencia (W): "))
                fp = float(input("Factor de potencia: "))
                va = w / fp
            else:
                print("Opción no válida, vuelve a intentarlo")
                continue  # vuelve a empezar el bucle sin incrementar contador

            print(f"VA del dispositivo: {va:.2f} VA")
            
            total_va += va
            contador_disp += 1  # incrementamos el contador

        print(f"\nVA total necesario para el SAI: {total_va:.2f} VA")
    
    elif eleccion == 4:
        Conocimiento_VA = input("¿Conoces el VA? Para sí escribe 1, para no escribe 2: ")

        if Conocimiento_VA == "1":
            VA = float(input("¿Cuántos VA tenemos?: "))
            resultado = VA * 1.16
            print(f"VAi recomendado: {resultado:.2f} VA")
            
        elif Conocimiento_VA == "2":
            V = float(input("¿Cuánto voltaje tenemos? "))
            A = float(input("¿Cuánta intensidad tenemos? "))
            fp = float(input("Factor de potencia: "))
            VA = V * A * fp
            resultado = VA * 1.16
            print(f"VAi recomendado: {resultado:.2f} VA")

    elif eleccion == 5:
        print("=== Calculadora de SAI Completa ===\n")

        # 1 Calcular VA de cada equipo y VA total
        n_equipos = int(input("Cuántos equipos hay? "))
        VA_total = 0

        for i in range(1, n_equipos+1):
            print(f"\nEquipo {i}:")
            tipo = input("Conoces (1) Voltaje y Corriente o (2) Potencia en W? ")

            if tipo == "1":
                V = float(input("Voltaje (V): "))
                A = float(input("Corriente (A): "))
                fp = float(input("Factor de potencia: "))
                VA = V * A * fp
            elif tipo == "2":
                W = float(input("Potencia (W): "))
                fp = float(input("Factor de potencia: "))
                VA = W / fp
            else:
                print("Opción no válida, se omite este equipo")
                continue

            print(f"VA del equipo {i}: {VA:.2f} VA")
            VA_total += VA

        print(f"\nVA total del SAI necesario: {VA_total:.2f} VA")

        # 2 Calcular VAi recomendado
        factor_fabricante = 1.16
        VAi = VA_total * factor_fabricante
        print(f"VAi recomendado según fabricante: {VAi:.2f} VA\n")

        # 3 Autonomía proporcional
        respuesta = input("¿Deseas calcular autonomía proporcional? (s/n): ").lower()
        if respuesta == "s":
            T_nominal = float(input("Autonomía nominal del SAI (minutos): "))
            C = float(input("Capacidad nominal del SAI (VA): "))
            if VA_total != 0:
                autonomia_prop = T_nominal * (C / VA_total)
            else:
                autonomia_prop = 0
            print(f"Autonomía proporcional aproximada: {autonomia_prop:.2f} minutos\n")

        # 4 Autonomía con varias baterías
        respuesta = input("¿Deseas calcular autonomía con baterías? (s/n): ").lower()
        if respuesta == "s":
            n_baterias = int(input("Cuántas baterías diferentes tienes?: "))
            energia_total = 0  # acumulador de energía total

            for i in range(1, n_baterias+1):
                print(f"\nBatería {i}:")
                V = float(input("Voltaje (V): "))
                Ah = float(input("Capacidad (Ah): "))
                fp_bat = float(input("Factor de potencia de la batería: "))
                energia_total += V * Ah * fp_bat

            if VA_total != 0:
                autonomia_bat = (energia_total / VA_total) * 60
            else:
                autonomia_bat = 0

            print(f"\nAutonomía aproximada con todas las baterías: {autonomia_bat:.2f} minutos")

    elif eleccion == 6:
        print("Bye")
        exit()
    else:
        print("Huh¿?")