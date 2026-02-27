#Par Impar

# a = 10
# b = 5
# if a > b:#True
#     print('A es mayor que B')

number = int(input("Ingrese un numero: "))
#If anindados
if number > 0:
    if number % 2 == 0:
        print(f"El numnero {number} es par positivo")
    else:
        print(f"El numnero {number} es impar positivo")
elif number < 0:
    if number % 2 == 0:
        print(f"El numnero {number} es par negativo")
    else:
        print(f"El numnero {number} es impar negativo")
else:
    print("El numero es 0")