# -*- coding: utf-8 -*-
"""
Created on Mon Apr  7 22:21:01 2025

@author: Lenovo
"""
#Regresion lineal simple
#Importacion de librerias
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split


# Importar el data set
dataset = pd.read_csv('Salary_data.csv')
X = dataset.iloc[:, :-1].values#Localiza elementos filas y columnas por su posicion con values solo extrae sus valores, toma todas excepto la ultima
y = dataset.iloc[:, 1].values

#Dividir datos para entrenamiento y testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=1/3, random_state = 0)

# Crear modelo de regresion lineal simple con el conjunto de entrenamiento
from sklearn.linear_model import LinearRegression
regression = LinearRegression()
regression.fit(X_train, y_train)

#Predecir el conjunto de testing
y_pred = regression.predict(X_test)


#Visualizar los resultados de entrenamiento
plt.scatter(X_train, y_train, color="red")
plt.plot(X_train, regression.predict(X_train),color="blue")
plt.title("Sueldo vs años de Experiencia")
plt.xlabel("Años de Experiencia")
plt.ylabel("Sueldo (en $)")
plt.show()

#Visualizar los resultados de test
plt.scatter(X_test, y_test, color="red")
plt.plot(X_train, regression.predict(X_train),color="blue")
plt.title("Sueldo vs años de Experiencia (conjunto de pruebas")
plt.xlabel("Años de Experiencia")
plt.ylabel("Sueldo (en $)")
plt.show()