#Plantilla para el preprocesado de datos
#Importar el dataset
dataset = read.csv("Data/Data.csv")
#Si solo quiero ciertos datos o columnas primer parte filas, segunda columnas
#dataset = dataset[,2:3]

#Divir los datos en conjunto de entramiento y conjunto de testing
#Instalar paquetes install.packages("caTools")
library(caTools)
set.seed(123)
split = sample.split(dataset$Purchased, SplitRatio = 0.8)
training_set = subset(dataset, split == TRUE)
testing_set = subset(dataset, split ==FALSE)

#Escalado de valores No siempre se hacer
# training_set[,2:3] = scale(training_set[,2:3])
# testing_set[,2:3] = scale(testing_set[,2:3])

