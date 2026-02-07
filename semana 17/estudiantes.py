

estudiantes = {}

while True:
    print("\n--- MENÚ ---")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Eliminar estudiante")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    
    if opcion == "1":
        nombre = input("Nombre del estudiante: ")
        calificacion = input("Calificación: ")
        estudiantes[nombre] = calificacion
        print("Estudiante agregado correctamente.")

    
    elif opcion == "2":
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados.")
        else:
            print("\nLista de estudiantes:")
            for nombre in estudiantes:
                print(nombre, "-", estudiantes[nombre])

    
    elif opcion == "3":
        nombre = input("Ingrese el nombre del estudiante a buscar: ")
        if nombre in estudiantes:
            print("Calificación de", nombre, ":", estudiantes[nombre])
        else:
            print("Estudiante no encontrado.")

    
    elif opcion == "4":
        nombre = input("Ingrese el nombre del estudiante a eliminar: ")
        if nombre in estudiantes:
            estudiantes.pop(nombre)
            print("Estudiante eliminado.")
        else:
            print("Estudiante no encontrado.")

    
    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida. Intente nuevamente.")
