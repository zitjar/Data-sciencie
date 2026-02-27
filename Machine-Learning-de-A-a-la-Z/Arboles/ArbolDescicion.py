# -*- coding: utf-8 -*-
"""
Created on Sun Apr 20 17:41:34 2025

@author: Lenovo
"""

# Arboles de descicion o regresion 
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Importar el data set
dataset = pd.read_csv('Position_Salaries.csv')
X = dataset.iloc[:, 1:2].values#Localiza elementos filas y columnas por su posicion con values solo extrae sus valores
y = dataset.iloc[:, 2].values

#Divir dataset entre entrenamiento y testing
"""from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state = 0)
"""

# Escalar datos, normalizacion de los datos no siempre se hace el escalado
"""
from sklearn.preprocessing import StandardScaler
scaler_X = StandardScaler()
X_train = scaler_X.fit_transform(X_train)
#Las variables dummies, se pueden o no escalar
X_test = scaler_X.transform(X_test)
"""

#Ajustar la regresion con el dataset
from sklearn.tree import DecisionTreeRegressor
regression = DecisionTreeRegressor(random_state=0)
regression.fit(X, y)

#Prediccion de los modelos
y_pred = regression.predict(([[6.5]]))

#Visualizacion de los resultados del modelo
X_grid = np.arange(min(X), max(X), 0.1)
X_grid = X_grid.reshape(len(X_grid), 1)

plt.scatter(X, y, color = "red")
plt.plot(X, regression.predict(X), color = "blue")
plt.grid()
plt.title("Modelo de regresion")
plt.xlabel("Posición del empleado")
plt.ylabel("Sueldo en dolares")
plt.show()
