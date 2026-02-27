import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

datos = sns.load_dataset("diamonds")
df = pd.DataFrame(datos)
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
# df_limpio = df.dropna()
#Grafica
plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.hist(df['carat'],  histtype='barstacked')
plt.title("Distribucion de peso en kilates")
plt.xlabel("Peso en kilates")
plt.ylabel("Frecuencia")
plt.subplot(1,2,2)
plt.hist(df['price'],  histtype='barstacked')
plt.xlabel("Precio en dolares")
plt.ylabel("Frecuencia")
plt.tight_layout()
plt.show()

#Relacion peso precio
plt.figure(figsize=(10,5))
sns.scatterplot(x='carat', y='price', data=df, alpha=0.5)
plt.title("Relacion peso precio")
plt.xlabel("Peso en kilates")
plt.ylabel("Precio en dolares")
plt.show()

#Boxplot precio por claridad
plt.figure(figsize=(8,5))
sns.boxplot(x='clarity',y='price', data=df, order=['I1','SI2','SI1','VS2','VS1','WS2','WS1','IF'])
plt.title("precio por claridad")
plt.xlabel("Claridad")
plt.ylabel("Precio")
plt.show()