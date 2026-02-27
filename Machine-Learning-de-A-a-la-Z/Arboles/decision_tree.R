#Arbol de decision para regresion

#Importar el dataset
dataset = read.csv("Arboles/Position_Salaries.csv")
#Si solo quiero ciertos datos o columnas primer parte filas, segunda columnas
dataset = dataset[,2:3]

#Divir los datos en conjunto de entramiento y conjunto de testing
#Instalar paquetes install.packages("caTools")
library(caTools)
set.seed(123)

#Creacion del modelo
library(rpart)
regression = rpart(formula = Salary ~ ., data = dataset, 
                   control = rpart.control(minsplit = 1))

#Prediccion con el modelo
y_pred = predict(regression, newdata = data.frame(Level = 6.5))


# Visualizacion del modelo arbol de regresion
library(ggplot2)

X_grid = seq(min(dataset$Level), max(dataset$Level), 0.1)

ggplot()+
  geom_point(aes(x = dataset$Level, y = dataset$Salary), color = "red", size = 5)+
  geom_line(aes(x=X_grid, y = predict(regression, newdata=data.frame(Level = X_grid))), color = "blue", linewidth = 2, alpha = .5)+
  ggtitle("Predicción (Modelo arbol de decision)")+
  xlab("Nivel del empleado")+
  ylab("Sueldo en dolares")
