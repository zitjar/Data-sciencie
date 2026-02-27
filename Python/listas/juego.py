import random

print("Bienvenido al juego de adivina el numero")
numero_secreto = random.randint(1,100)
intentos_maximos = 10
intentos_realizados = 0

while intentos_realizados < intentos_maximos:
    intento = int(input("Adivina el numero (Entre 1 y 100): "))
    intentos_realizados += 1

    if intento == numero_secreto:
        print(f"¡Felicidades! adivinaste el numero en {intentos_realizados} intentos.")
        break
    elif intento < numero_secreto:
        print(f"El numero es mayor. \nte quedan {intentos_maximos-intentos_realizados} intentos: ")
    else:
        print(f"El numero es menor. \nte quedan {intentos_maximos-intentos_realizados} intentos: ")

if intentos_realizados == intentos_maximos:
    print("¡Game Over!")