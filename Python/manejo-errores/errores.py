c = 0
suma = 0
while c < 3:
    try:
        n = int(input(f"Ingrese un numero {c+1} "))
        suma += n
        c += 1
    except:
        print("Error: Solo ingrese numero enteros")
    else:
        print("Todo funciono correctamente")
    finally:
        print("Fin de la ejecución")
print(f"La suma total es: {suma}")