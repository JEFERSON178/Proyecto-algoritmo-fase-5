# -----------------------------
# Proyecto Fase 5 
# Pilas (historial), Colas (revisión), Ordenamientos
# -----------------------------

# Historial usando lista como pila
historial = []

# Revisión usando lista como cola
revision = []

# Lista de números para ordenar
datos = []

while True:
    print("\n--- Menú ---")
    print("1. Agregar acción al historial")
    print("2. Quitar última acción del historial")
    print("3. Mostrar historial")
    print("4. Agregar elemento a revisión")
    print("5. Procesar revisión")
    print("6. Mostrar revisión pendiente")
    print("7. Agregar número a lista de datos")
    print("8. Ordenar lista con burbuja")
    print("9. Ordenar lista con inserción")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        accion = input("Escribe la acción: ")
        historial.append(accion)  # agrego al historial
        print("Agregado al historial.")
    elif opcion == "2":
        if historial:
            print("Quitado:", historial.pop())  # quito la última acción
        else:
            print("Historial vacío.")
    elif opcion == "3":
        print("Historial:", historial[::-1])  # mostrar de último a primero
    elif opcion == "4":
        elemento = input("Elemento para revisión: ")
        revision.append(elemento)  # agrego a la cola
        print("Agregado a revisión.")
    elif opcion == "5":
        if revision:
            print("Procesado:", revision.pop(0))  # saco el primero
        else:
            print("Revisión vacía.")
    elif opcion == "6":
        print("Revisión pendiente:", revision)
    elif opcion == "7":
        try:
            num = int(input("Número a agregar: "))
            datos.append(num)
            print("Número agregado.")
        except:
            print("Debe ser un número.")
    elif opcion == "8":
        # Burbuja
        for i in range(len(datos)-1):
            for j in range(len(datos)-1-i):
                if datos[j] > datos[j+1]:
                    datos[j], datos[j+1] = datos[j+1], datos[j]
        print("Lista ordenada (Burbuja):", datos)
    elif opcion == "9":
        # Inserción
        for i in range(1, len(datos)):
            key = datos[i]
            j = i - 1
            while j >= 0 and datos[j] > key:
                datos[j+1] = datos[j]
                j -= 1
            datos[j+1] = key
        print("Lista ordenada (Inserción):", datos)
    elif opcion == "0":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida.")
