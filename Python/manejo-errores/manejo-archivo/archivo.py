from io import open
from os import path
def escribir_archivo():
    archivo = open("texto.txt",'w')
    archivo.write("Hola mundo de python")
    archivo.close()

def leer_archivo():
    if path.isfile('texto.txt'):
        archivo = open("texto.txt",'r')
        # textos = archivo.read()
        textos = archivo.readlines()
        archivo.close()
        print(textos)
    else:
        print('No existe el archivo')

def agregar_datos():
    if path.isfile('texto.txt'):
        archivo = open("texto.txt",'a')
        archivo.write("\nHola Jose")
        archivo.close()
    else:
        print('No existe el archivo')

def modificar_datos():
    if path.isfile('texto.txt'):
        archivo = open("texto.txt",'r+')
        textos = archivo.readlines()
        print(textos)
        textos[1] = "Hola alan celaya\n"
        # archivo.write("\nHola luis")
        print(textos)
        archivo.seek(0)
        archivo.writelines(textos)
        archivo.close()
        print(textos)
    else:
        print('No existe el archivo')

def eliminar():
    archivo = open("texto.txt",'w')
    archivo.close()

#escribir_archivo()
# leer_archivo()
# agregar_datos()
# modificar_datos()
eliminar()