import random
from typing import Dict
#La funcion devcuelve mensajes aleatorios
def random_format()->str:
    #Lista de formatos de mensajes aleatorios
    formats = [
        "¡Hola, {}! ¡Bienvenido!",
        "¡Es genial verte, {}!",
        "¡Saludos, {}! ¡Encantado de conocerte!"
    ]
    #Seleccionar aleatoriamente un formato de mensaje especificando un +indice aleatorio
    #Para la lista de formatos
    return random.choice(formats)

def hello(name:str)->str:
    if name == '':
        return f"Error: nombre vacío"
    
    message = random_format().format(name)
    return message

def hellos(*names:str)-> Dict[str,str]:
    messages = {}
    for name in names:
        message = hello(name)
        messages[name] = message
    return messages