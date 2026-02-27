# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 18:26:26 2025

@author: Lenovo
"""
#Plantilla de regresion

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Importar el data set
dataset = pd.read_csv('Data.csv')
X = dataset.iloc[:, :-1].values#Localiza elementos filas y columnas por su posicion con values solo extrae sus valores
y = dataset.iloc[:, 3].values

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
regression = "Aqui va el modelo de regresión"


#Prediccion de los modelos
y_pred = regression.predict(([[6.5]]))

#Visualizacion de los resultados del modelo
X_grid = np.arange(min(X), max(X), 0.1)
X_grid = X_grid.reshape(len(X_grid), 1)

plt.scatter(X, y, color = "red")
plt.plot(X_grid, regression.predict(X_grid), color = "blue")
plt.grid()
plt.title("Modelo de regresion")
plt.xlabel("Posición del empleado")
plt.ylabel("Sueldo en dolares")
plt.show()


