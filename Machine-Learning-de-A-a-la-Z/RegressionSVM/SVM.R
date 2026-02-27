#Plantilla para el preprocesado de datos
#Importar el dataset
dataset = read.csv("RegressionSVM/Position_Salaries.csv")
#Si solo quiero ciertos datos o columnas primer parte filas, segunda columnas
dataset = dataset[,2:3]

#Divir los datos en conjunto de entramiento y conjunto de testing
#Instalar paquetes install.packages("caTools")
library(caTools)
set.seed(123)

#Creacion del modelo
library(e1071)
regression = svm(formula = Salary ~ ., data = dataset, type="eps-regression", kernel = "radial")

#Prediccion con el modelo
y_pred = predict(regression, newdata = data.frame(Level = 6.5))


# Visualizacion del modelo SVR
library(ggplot2)

X_grid = seq(min(dataset$Level), max(dataset$Level), 0.1)

ggplot()+
  geom_point(aes(x = dataset$Level, y = dataset$Salary), color = "red")+
  geom_line(aes(x=dataset$Level, y = predict(regression, newdata=data.frame(Level = dataset$Level))), color = "blue")+
  ggtitle("Predicción (Modelo SVR)")+
  xlab("Nivel del empleado")+
  ylab("Sueldo en dolares")