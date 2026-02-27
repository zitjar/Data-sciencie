# -*- coding: utf-8 -*-
"""
Created on Sun Apr  6 20:43:28 2025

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

#codificar datos categoricos convertir strings en numeros
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.compose import ColumnTransformer
 
ct = ColumnTransformer(
    [('one_hot_encoder', OneHotEncoder(categories='auto'), [0])],   
    remainder='passthrough'                        
)
X = np.array(ct.fit_transform(X), dtype=np.float64)

labelencoder_y = LabelEncoder()
y = labelencoder_y.fit_transform(y)
