#Comentarios

#Definicion de variables
# name = 'Alan'
# age = 29

# entrada de datos 

name = input("Ingrese su nombre: ")
age = input("Ingrese su edad: ")

#Salida de datos
print(f'Mi nombre es {name} y tengo {age} años.')

#Entrada de datos por script

import sys

data = sys.argv

print(f'Hola {data[1]}')