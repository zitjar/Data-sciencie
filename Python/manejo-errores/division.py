divi = 0
try: 
    a = int(input("Ingrese el dividendo: "))
    b = int(input("Ingrese el divisor "))

    divi = a / b

except ValueError:
    print("Error solo ingrese numeros")
except ZeroDivisionError:
    print("Error: No se puede entre 0")

except Exception as error:
    print("Ha ocurrido un error no previsto ", type(error).__name__)
print("La división es: ", divi)