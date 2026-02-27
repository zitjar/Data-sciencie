# -*- coding: utf-8 -*-
"""
Created on Sat Apr 19 21:17:29 2025

@author: Lenovo
"""
# SVR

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

from sklearn.preprocessing import StandardScaler
scaler_X = StandardScaler()
sc_y = StandardScaler()

X = scaler_X.fit_transform(X)


y = sc_y.fit_transform(y.reshape(-1,1))


#Ajustar la regresion con el dataset
from sklearn.svm import SVR
regression = SVR(kernel = "rbf")
regression.fit(X,y)

#Prediccion de los modelos

y_pred = sc_y.inverse_transform(regression.predict((scaler_X.transform(np.array([[6.5]])))).reshape(-1,1))
#y_pred = sc_y.inverse_transform(y_pred)

#Visualizacion de los resultados del modelo
X_grid = np.arange(min(X), max(X), 0.1)
X_grid = X_grid.reshape(len(X_grid), 1)

plt.scatter(X,y, color = "red")
plt.plot(X_grid, regression.predict(X_grid), color = "blue")
plt.grid()
plt.title("Modelo de regresion")
plt.xlabel("Posición del empleado")
plt.ylabel("Sueldo en dolares")
plt.show()

# Visualización de los resultados del SVR (sin valores intermedios y sin las variables escaladas)
X_1 = scaler_X.inverse_transform(X)
y_1 = sc_y.inverse_transform(y)
plt.scatter(X_1, y_1, color = "red")
plt.plot(X_1, sc_y.inverse_transform(regression.predict(scaler_X.transform(X_1)).reshape(-1,1)), color = "blue")
plt.title("Modelo de Regresión (SVR) (sin valores intermedios y sin las variables escaladas)")
plt.xlabel("Posición del empleado")
plt.ylabel("Sueldo (en $)")
plt.show()



