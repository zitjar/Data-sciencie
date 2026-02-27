# -*- coding: utf-8 -*-
"""
Created on Fri Apr  4 14:07:08 2025

@author: Lenovo
"""

# Plantilla de preprocesado
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Importar el data set
dataset = pd.read_csv('Data.csv')
X = dataset.iloc[:, :-1].values#Localiza elementos filas y columnas por su posicion con values solo extrae sus valores
y = dataset.iloc[:, 3].values

#Divir dataset entre entrenamiento y testing
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state = 0)

# Escalar datos, normalizacion de los datos no siempre se hace el escalado
"""
from sklearn.preprocessing import StandardScaler
scaler_X = StandardScaler()
X_train = scaler_X.fit_transform(X_train)
#Las variables dummies, se pueden o no escalar
X_test = scaler_X.transform(X_test)
"""

"""
Antes, utilizábamos como variables independientes

X_opt = X[:, [0,1,2,3,4,5]]
siendo esto un ndarray de Python, sin embargo ahora necesitaremos declararlo como:

X_opt = X[:, [0,1,2,3,4,5]].tolist()

para que la función OLS siga funcionando. De hecho, en el interior de la función backwardElimination donde creamos un objeto regressor_OLS, con la sintaxis

regressor_OLS = sm.OLS(y, x).fit()

ahora la variable independiente deberá ser modificada por

regressor_OLS = sm.OLS(y, x.tolist()).fit()
"""