# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 14:28:38 2025

@author: Lenovo
"""

#Regresion polinomica
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Importar el data set
dataset = pd.read_csv('Position_Salaries.csv')
X = dataset.iloc[:, 1:2].values#Localiza elementos filas y columnas por su posicion con values solo extrae sus valores
y = dataset.iloc[:, 2].values

#En este caso no es necesario dividir el dataset debido a que hay pocas variables y todas tienen cierta relacion

#Ajustar la regresion lineal con el dataset
from sklearn.linear_model import LinearRegression
linear_regression = LinearRegression()
linear_regression.fit(X,y)

#Ajustar la regresion polinomica con el dataset
from sklearn.preprocessing import PolynomialFeatures

poly_reg = PolynomialFeatures(degree = 6)
X_poly  = poly_reg.fit_transform(X)
lin_reg_2 = LinearRegression()
lin_reg_2.fit(X_poly, y)

# Visualizacion de los resultados del modelo lineal
plt.scatter(X, y, color = "red")
plt.plot(X, linear_regression.predict(X), color = "blue")
plt.title("Modelo de regresion lineal")
plt.xlabel("Posición del empleado")
plt.ylabel("Sueldo en dolares")
plt.show()

#Visualizacion de los resultados del modelo polinomico
X_grid = np.arange(min(X), max(X), 0.1)
X_grid = X_grid.reshape(len(X_grid), 1)

plt.scatter(X, y, color = "red")
plt.plot(X_grid, lin_reg_2.predict(poly_reg.fit_transform(X_grid)), color = "blue")
plt.grid()
plt.title("Modelo de regresion polinomico")
plt.xlabel("Posición del empleado")
plt.ylabel("Sueldo en dolares")
plt.show()

#Prediccion de los modelos
linear_regression.predict([[6.5]])

lin_reg_2.predict(poly_reg.fit_transform([[6.5]]))












