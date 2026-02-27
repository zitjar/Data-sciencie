# -*- coding: utf-8 -*-
"""
Created on Sun Apr  6 20:43:39 2025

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

#Limpieza o tratamiento de los Nas o datos vacios
from sklearn.impute import SimpleImputer #Bibliotecar para modelar, cambiar datos vacios por la media de los datos
imputer = SimpleImputer(missing_values = np.nan, strategy = "mean",fill_value=None, verbose=0, copy=True, add_indicator=False)
imputer = imputer.fit(X[:, 1:3])
X[:, 1:3] = imputer.transform(X[:, 1:3])