import pandas as pd
import numpy as np

def cargaDatos(ruta, fichero, separador=','):
    datos = pd.read_csv(ruta+fichero, sep=separador)
    return datos
    
def dameColumnas(datos):
    return datos.columns

def guardarDatos(datos, ruta, fichero):
    datos.to_csv(ruta+fichero)
    return True

def cambiaColumnas(datos, columnas):
    if len(datos.columns) != len(columnas):
        raise ValueError("El número de nombres de columnas no coincide con el número de columnas del DataFrame.")
    datos.columns = columnas
    return datos

def dameEstadisticos(datos, tipo='numerico'):
    """tipo numerico o todos"""
    if tipo == 'numerico':
        return datos.describe()
    else:
        return datos.describe(include='all')

def reemplazarNulos(datos, columna):
    media = datos[columna].mean()
    datos[columna].replace(np.nan, media, inplace = True)
    return datos

def cambiaTipo(columna, tipo='float64'):
    #columna = columna.astype(tipo)
    columna = pd.to_numeric(columna, errors = 'coerce')
    return columna

def renombrarColumna(datos, cambio):
    datos.rename(columns=columna, inplace=True)
    return datos

def normalizaColumna(datos, columna):
    datos[columna]=datos[columna]/datos[columna].max()
    return datos

def obtenerDummies(datos, columna):
    datos = pd.get_dummies(datos[columna])
    return datos


if __name__ == '__main__':
    ruta = 'Dataset/'
    fichero = 'precios-coches.csv'
    datos = cargaDatos(ruta, fichero)
    print(datos.head(5))
    print(dameColumnas(datos))
    guardarDatos(datos, ruta,'copia.csv')
    titulos_cabecera = ['indice','nombre','localizacion','año','kilometros recorridos','combustible','transmision','tipo propietario','kilometraje','Motor','potencia','asientos','precio']
    cambiaColumnas(datos, titulos_cabecera)
    print(datos.columns)
    print(dameEstadisticos(datos,'todos'))
    print(dameEstadisticos(datos))
    cambiaTipo(columna, 'float64')
    