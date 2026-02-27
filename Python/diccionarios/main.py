#Inicializar lista vacia
registro_estudiantes = []

while True:
    print("1. Registrar estudiante: ")
    print("2. Mostar registro: ")
    print("3. Salir: ")

    opcion = input("Seleccione una opción: ")
    if opcion == '1':
        nombre = input ("Ingrese el Nombre del Estudiante: ")
        edad = input ("Ingrese la Edad del Estudiante: ")
        curso = input ("Ingrese el Curso del Estudiante: ")
        #Crear un diccionario con la informacion del estudiante
        estudiante = {'Nombre':nombre, "Edad":edad, "Curso":curso}
        registro_estudiantes.append(estudiante)
        print("Estudiante Registrado Exitosamente\n")
    elif opcion == '2':
        if registro_estudiantes:
            print("\nRegistro de estudiante")
            for estudiante in registro_estudiantes:
                print(f'Nombre: {estudiante['Nombre']}, Edad: {estudiante['Edad']}, Curso:{estudiante['Curso']}')
            print()
        else:
            print("El registro de estudiantes esta vacío\n")
    elif opcion == '3':
        print("Saliendo del programa ¡Hasta luego!")
        break
    else:
        print("Opción invalida. Intente de nuevo\n")