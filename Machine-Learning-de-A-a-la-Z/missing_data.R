#Plantilla para el preprocesado de datos faltantes
#Importar el dataset
dataset = read.csv("Data/Data.csv")

# Tratamiento de los valores Nas
#Para acceder a las variables se usa el signo de dolar
dataset$Age = ifelse(is.na(dataset$Age), 
                     ave(dataset$Age, FUN = function(x) mean(x, na.rm = TRUE)), 
                     dataset$Age)

dataset$Salary = ifelse(is.na(dataset$Salary),
                        ave(dataset$Salary, FUN = function(x) mean(x, na.rm = TRUE)),
                        dataset$Salary)