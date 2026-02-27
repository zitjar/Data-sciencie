#Regresion lineal simple 
#Plantilla para el preprocesado de datos
#Importar el dataset
dataset = read.csv("LinearRegresion/Salary_Data.csv")
#Si solo quiero ciertos datos o columnas 
# dataset = dataset[,2:3]

#Divir los datos en conjunto de entramiento y conjunto de testing
#Instalar paquetes install.packages("caTools")
library(caTools)
set.seed(123)
split = sample.split(dataset$Salary, SplitRatio = 2/3)
training_set = subset(dataset, split == TRUE)
testing_set = subset(dataset, split ==FALSE)

# Ajustar el modelo de regression lineal simple con el conjunto de entramiento
regressor = lm(formula= Salary ~ YearsExperience, data= training_set)
summary(regressor)

# Predicir resultados con el conjunto de test
y_pred = predict(regressor, newdata = testing_set)

#Visualizacion de los resultados en el conjunto de entrenamiento
library(ggplot2)

ggplot() +
  geom_point(aes(x = training_set$YearsExperience, y = training_set$Salary), 
             color="red")+
  geom_line(aes(x = training_set$YearsExperience, y = predict(regressor, newdata = training_set)
                ),color="blue")+
  ggtitle("Sueldo vs años de experiencia (Conjunto de entrenamiento)")+
  xlab("Años de Experiencia")+
  ylab("Sueldo ($)")

#Visualizacion de los resultados en el conjunto de pruebas
ggplot() +
  geom_point(aes(x = testing_set$YearsExperience, y = testing_set$Salary), 
             color="red")+
  geom_line(aes(x = training_set$YearsExperience, y = predict(regressor, newdata = training_set)
  ),color="blue")+
  ggtitle("Sueldo vs años de experiencia (Conjunto de de testing)")+
  xlab("Años de Experiencia")+
  ylab("Sueldo ($)")