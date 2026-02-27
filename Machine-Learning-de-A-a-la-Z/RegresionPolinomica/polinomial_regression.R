#Regresion polinomica
#Importar el dataset
dataset = read.csv("Position_Salaries.csv")
dataset = dataset[,2:3]
#Divir los datos en conjunto de entramiento y conjunto de testing
#Instalar paquetes install.packages("caTools")
# library(caTools)
# set.seed(123)
# split = sample.split(dataset$Purchased, SplitRatio = 0.8)
# training_set = subset(dataset, split == TRUE)
# testing_set = subset(dataset, split ==FALSE)

#Ajustar modelo  de regresion lineal con el conjunto de datos
lin_reg = lm(formula = Salary ~ ., data = dataset)
summary(lin_reg)

#Ajustar modelo de regresion polinomica con el conjunto de datos
#Ajustar variables elevandolas
dataset$Level2 = dataset$Level^2
dataset$Level3 = dataset$Level^3
dataset$Level4 = dataset$Level^4
dataset$Level5 = dataset$Level^5
poly_reg = lm(formula = Salary ~ ., data=dataset)
summary(poly_reg)

#Visualizacion del modelo lineal
library(ggplot2)
ggplot() +
  geom_point(aes(x = dataset$Level, y = dataset$Salary),color = "red") +
  geom_line(aes(x = dataset$Level, y = predict(lin_reg, newdata = dataset)), color= "blue")+
  ggtitle("Prediccion lineal del sueldo en funcion del nivel del empleado")+
  xlab("Nivel del empleado")+
  ylab("Sueldo en Dolares")


#Visualizacion del modelo polinomico

ggplot() +
  geom_point(aes(x = dataset$Level, y = dataset$Salary),color = "red") +
  geom_line(aes(x = dataset$Level, y = predict(poly_reg, newdata = dataset)), color= "blue")+
  ggtitle("Prediccion polinomial del sueldo en funcion del nivel del empleado")+
  xlab("Nivel del empleado")+
  ylab("Sueldo en Dolares")

#Prediccion de nuevo resultados con regresion lineal
y_pred = predict(lin_reg, newdata = data.frame(Level = 6.5))

#Prediccio de nuevos resultados con regresion lineal

y_pred_pol = predict(poly_reg, newdata = data.frame(Level = 6.5,
                                                    Level2 = 6.5 ^2,
                                                    Level3 = 6.5 ^3,
                                                    Level4 = 6.5 ^4,
                                                    Level5 = 6.5 ^5))




