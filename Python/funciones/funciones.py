def saluda(nombre:str, edad:int):
    print(f"Hola, {nombre} y tu edad es {edad}")

saluda(edad = 25 ,nombre = "Alan")

#Argumentos indefinidos
#a:Anotaciones
def suma(a:int, b:int)-> int:
    resultado:int = a + b
    return resultado


print(f"La suma es: {suma(40,50,30,50)}")


def f_externa():
    z = 30
    def f_interna():
        print(z)
    f_interna()

f_externa()
#Argumentos indefinidos por nombre
def otra_funcion(**kwargs):
    print(kwargs)
otra_funcion(a = "A", b="B", uno = 1)