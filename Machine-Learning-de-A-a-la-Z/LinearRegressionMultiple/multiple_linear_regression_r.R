#Regresion lineal multiple
#Plantilla para el preprocesado de datos
#Importar el dataset
dataset = read.csv("LinearRegressionMultiple/50_Startups.csv")
#Si solo quiero ciertos datos o columnas 
# dataset = dataset[,2:3]
dataset$State = factor(dataset$State,
                         levels = c("New York","California","Florida"),
                         labels=c(1,2,3))
#Divir los datos en conjunto de entramiento y conjunto de testing
#Instalar paquetes install.packages("caTools")
library(caTools)
set.seed(123)
split = sample.split(dataset$Profit, SplitRatio = 0.8)
training_set = subset(dataset, split == TRUE)
testing_set = subset(dataset, split ==FALSE)

#Ajustar el modelo de regresión lineal multiple con el conjunto de entrenamiento
regression = lm(formula = Profit ~ .,data = training_set)

summary(regression)

#Predecir los resultados con el conjunto de testing

y_pred = predict(regression, newdata = testing_set)

# Contruir un modelo optimo con la eliminación hacia atrás
SL = 0.05 #nivel de significancia
regression = lm(formula = Profit ~ R.D.Spend + Administration + Marketing.Spend + State,data = dataset)
summary(regression)

# Eliminar variable basado en el p valor más alto y el nivel de significacion el cual es menor a 0.05
regression = lm(formula = Profit ~ R.D.Spend + Administration + Marketing.Spend ,data = dataset)
summary(regression)

regression = lm(formula = Profit ~ R.D.Spend + Marketing.Spend ,data = dataset)
summary(regression)

regression = lm(formula = Profit ~ R.D.Spend ,data = dataset)
summary(regression)

