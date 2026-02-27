class Persona(object):
    def __init__(self, nombre):
        self.nombre = nombre

    def moverse():
        print("Ando caminando")

class Atleta(Persona):

    def moverse():
        print("Ando corriendo")

class Ciclista(Persona):

    def moverse():
        print("Ando en bicicleta")