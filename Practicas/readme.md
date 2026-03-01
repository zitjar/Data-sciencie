# 🧪 Proyectos de Ciencia de Datos — Prácticas Propias

Proyectos desarrollados de forma independiente para validar y consolidar conocimientos en Ciencia de Datos, Machine Learning y visualización con Python. Cada proyecto parte de un dataset real e incluye análisis exploratorio, preprocesamiento, modelado y evaluación de resultados.

---

## 📁 Proyectos

---

### 🌿 Predicción de Emisiones de CO₂ — Canada
**Archivos:** `CO2_Emissions_Canada_practice_regression_linear.ipynb` / `CO2_Emissions_Canada_practice_regression_linear_mejorado.ipynb`

**Descripción:**  
Análisis de las emisiones de CO₂ de vehículos canadienses. Se exploran los factores técnicos (tamaño del motor, cilindros, tipo de combustible, consumo) que más influyen en las emisiones, y se construye un modelo de regresión lineal para predecirlas. Incluye una versión mejorada del mismo proyecto.

**Lo que se hizo:**
- Carga, limpieza y exploración inicial del dataset (nulos, duplicados, estadística descriptiva)
- Visualización de distribuciones por marca, clase de vehículo y tipo de combustible
- Análisis de cuartiles, coeficiente de variación y matriz de correlación con heatmap
- Selección automática de las variables más correlacionadas con la variable objetivo
- Entrenamiento de modelo de Regresión Lineal con evaluación MAE, RMSE y R²

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn

---

### 💼 Predicción de Salarios por Nivel de Puesto
**Archivo:** `Position_Salaries_practice.ipynb`

**Descripción:**  
Comparación entre regresión lineal y polinómica para predecir salarios según el nivel de puesto. El proyecto demuestra por qué un modelo lineal falla ante relaciones no lineales y cómo la regresión polinómica se adapta mejor.

**Lo que se hizo:**
- Análisis exploratorio y visualización de la relación nivel-salario
- Entrenamiento y comparación de Regresión Lineal vs Regresión Polinómica (grado 5)
- Predicción sobre un valor fuera del conjunto de entrenamiento (Level 7.5)
- Interpretación: el modelo lineal sobreestimó $411K vs $237K del polinómico
- Evaluación con R² y MSE para ambos modelos

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Scikit-learn (PolynomialFeatures)

---

### 🔬 Clasificación de Tumores — Breast Cancer (SVM)
**Archivo:** `breast_cancer_practices.ipynb`

**Descripción:**  
Clasificación de tumores como malignos o benignos usando Support Vector Machine con distintos kernels. Se compara el rendimiento de kernel lineal, polinómico y RBF.

**Lo que se hizo:**
- Carga del dataset desde `sklearn.datasets` y exploración inicial
- Escalado de variables con StandardScaler y división train/test (70/30)
- Entrenamiento y evaluación de 3 kernels: lineal (98% accuracy), polinómico (89% → 99% ajustando degree), RBF (97%)
- Evaluación con matriz de confusión, precisión, recall y F1-score
- Visualización de clases en 2D e importancia de variables con coeficientes del modelo lineal
- Implementación de función reutilizable `evaluar_svm()` para probar distintos kernels y parámetros

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Scikit-learn (SVC, StandardScaler)

---

### 🛒 Análisis Exploratorio de Ventas — Superstore
**Archivo:** `analisis_exporatorio_de_datos.ipynb`

**Descripción:**  
Análisis exploratorio completo sobre un dataset de ventas retail. Cubre el ciclo completo de limpieza y preparación de datos: identificación de variables, tratamiento de nulos, conversión de tipos y análisis descriptivo.

**Lo que se hizo:**
- Exploración de estructura: shape, dtypes, valores nulos y duplicados
- Clasificación de variables en categóricas, numéricas e irrelevantes con criterio justificado
- Limpieza: eliminación de columnas irrelevantes, conversión a tipo `category` y tratamiento de nulos en Postal Code
- Análisis descriptivo completo con `describe(include='all')`
- Identificación de insights: 1,229 fechas únicas de orden y 1,326 de envío
- Definición de variables clave para análisis posterior: Segment, City, State, Sales, Category, Sub-Category

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Seaborn

---

### 💳 Predicción de Impago en Tarjetas de Crédito — UCI
**Archivo:** `default_of_credit_card_clients_practices.ipynb`

**Descripción:**  
Modelo predictivo para identificar clientes con alto riesgo de impago usando el dataset de 30,000 clientes de UCI. Enfoque en interpretabilidad y manejo de datos desbalanceados.

**Lo que se hizo:**
- Exploración del dataset (30,000 registros, variables demográficas y de comportamiento de pago)
- Renombramiento de columnas para mayor claridad (PAY_0 → PAY_SEPT, etc.)
- Análisis de distribuciones: límite de crédito, género, educación y estado civil
- Análisis de cuartiles, coeficiente de variación y matriz de correlación
- Ingeniería de variables: creación de variable `alto_riesgo`
- Modelos de clasificación: Regresión Logística y Random Forest
- Balanceo de clases con SMOTE
- Interpretabilidad con SHAP para explicar las decisiones del modelo

**Herramientas:** Python, Pandas, Matplotlib, Seaborn, Scikit-learn, SHAP, imbalanced-learn

---

### 📈 Predicción de Ingreso Neto — Mercado de Valores
**Archivo:** `stock_market_historical_prices_ingreso_neto.ipynb`

**Descripción:**  
Predicción del ingreso neto de empresas usando datos financieros históricos. Se aplica regresión lineal múltiple con variables como Total Revenue, Operating Income e Income Tax.

**Lo que se hizo:**
- Limpieza: eliminación de columnas con >50% de nulos, imputación con mediana
- Visualización de la relación entre Total Revenue y Net Income (muestra de 500 registros)
- Selección manual de 5 features financieras relevantes
- Entrenamiento de Regresión Lineal con división train/test (80/20)
- Visualización de valores reales vs predichos con línea ideal de referencia
- Evaluación con MSE y R²

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn

---

### 📊 Predicción de Earnings Per Share — Mercado de Valores
**Archivo:** `stock_market_historical_prices_Earnings_Per_Share.ipynb`

**Descripción:**  
Comparación de tres modelos para predecir las ganancias por acción (EPS) a partir de métricas financieras. Incluye selección automática de variables por correlación.

**Lo que se hizo:**
- Limpieza: eliminación de columnas con >50% de nulos, imputación con media
- Selección automática de las 5 variables más correlacionadas con Earnings Per Share
- Escalado con StandardScaler
- Entrenamiento y comparación de: Regresión Lineal, Decision Tree (max_depth=5) y Random Forest (100 estimadores)
- Evaluación comparativa con R² para los tres modelos

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn

---

### 🎲 Simulación Estadística con Datos Sintéticos
**Archivo:** `Practices_simulation.ipynb`

**Descripción:**  
Práctica de estadística descriptiva con datos simulados de clientes (edad, ingreso mensual, puntaje crediticio). Estructurado como guía didáctica con explicaciones detalladas de cada concepto.

**Lo que se hizo:**
- Generación de datos sintéticos reproducibles con `np.random.seed(42)`
- Cálculo e interpretación de media, moda, desviación estándar y varianza
- Visualización con histogramas y boxplots para detectar outliers
- Análisis de correlación con heatmap de Seaborn
- Interpretación: ¿Mayor ingreso implica mejor puntaje crediticio?

**Herramientas:** Python, Pandas, NumPy, Matplotlib, Seaborn

---

### 📐 Regresión Polinómica — Fundamentos
**Archivo:** `Regression_polynomial_basic.ipynb`

**Descripción:**  
Ejercicio de fundamentos que demuestra visualmente por qué la regresión lineal falla con datos no lineales y cómo la regresión polinómica resuelve el problema usando datos artificiales con relación cuadrática conocida.

**Lo que se hizo:**
- Generación de datos con relación cuadrática: `y = 4 + 3X + 2X²`
- Entrenamiento de regresión lineal y visualización del mal ajuste
- Transformación con `PolynomialFeatures(degree=2)` y entrenamiento del modelo polinómico
- Comparación de R² y MSE entre ambos modelos

**Herramientas:** Python, NumPy, Matplotlib, Scikit-learn

---

### 🤖 SVM — Introducción y Visualización del Hiperplano
**Archivo:** `svmLearn.ipynb`

**Descripción:**  
Introducción práctica a Support Vector Machine usando el dataset Iris (2 clases, 2 features). Incluye la visualización del hiperplano de separación y los márgenes del modelo.

**Lo que se hizo:**
- Preparación: selección de 2 clases y 2 features para visualización 2D
- Escalado con StandardScaler y división train/test
- Entrenamiento de SVM lineal con evaluación de accuracy
- Implementación de función `plot_svm()` para visualizar hiperplano y márgenes
- Visualización de la frontera de decisión con líneas de margen (--)

**Herramientas:** Python, NumPy, Matplotlib, Scikit-learn (SVC)

---

## 🛠️ Stack Tecnológico

| Categoría | Herramientas |
|-----------|-------------|
| Lenguaje | Python 3.x |
| Manipulación de datos | Pandas, NumPy |
| Visualización | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Interpretabilidad | SHAP |
| Balanceo de clases | imbalanced-learn (SMOTE) |
| Entorno | Jupyter Notebook |

---

## 🧠 Modelos aplicados

- Regresión Lineal Simple y Múltiple
- Regresión Polinómica
- Support Vector Machine (kernels: lineal, polinómico, RBF)
- Regresión Logística
- Árbol de Decisión (Decision Tree)
- Random Forest

---

## 👤 Autor

**Alan Jovani Celaya Aguirre**  
Data Scientist & QA Automation Engineer  
[GitHub](https://github.com/zitjar) • [LinkedIn](https://linkedin.com/in/tu-perfil)

---

> 💡 *Estos proyectos forman parte de mi transición profesional hacia la Ciencia de Datos e IA, complementando más de 4 años de experiencia en QA Automation y desarrollo de software.*