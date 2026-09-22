# 📦 E-Commerce Delivery Delay Prediction (Batch Pipeline)

Pipeline integral de procesamiento por lotes (*batch processing*) y Machine Learning diseñado para predecir retrasos en entregas logísticas de comercio electrónico a partir del dataset de Olist. Implementa una arquitectura modular de transformación, escalado e inferencia automatizable periódicamente.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Git Flow](https://img.shields.io/badge/Git%20Flow-Enabled-blue?style=for-the-badge)

---

## 📌 Descripción del Negocio y Solución

En operaciones logísticas y de comercio electrónico, los retrasos en las entregas impactan negativamente la experiencia del cliente y los costos operativos. 

Este proyecto implementa un pipeline *end-to-end* que toma las órdenes transaccionales sin procesar, aplica limpieza e ingeniería de características, normaliza variables numéricas mediante transformadores preentrenados y genera predicciones de riesgo de demora por lotes, depositando los resultados listos para su consumo en analítica de negocio o paneles de monitoreo.

---

## 🏗️ Arquitectura y Estructura del Repositorio

El proyecto separa responsabilidades entre experimentación, módulos funcionales y capas de persistencia de datos:

```text
mi_proyecto_batch/
├── anaconda_projects/
│   └── db/
│       └── project_filebrowser.db # Metadatos de entorno y catálogo de proyectos
├── data/
│   ├── 01_raw/                    # Datasets transaccionales originales (Olist)
│   ├── 01_processed/              # Datos limpios y normalizados para inferencia
│   └── 03_output/                 # Resultados consolidados con predicciones
├── models/
│   ├── modelo_retrasos_v1.pkl     # Modelo predictivo serializado
│   └── scaler_v1.pkl              # Transformador de escalado para normalización
├── notebooks/
│   ├── 01_eda_y_pruebas.ipynb     # Análisis exploratorio y validación de variables
│   └── 02_entrenamiento_modelo.ipynb # Entrenamiento, ajuste y exportación del modelo
├── src/
│   ├── data_handler.py            # Lectura, ingesta y persistencia de lotes de datos
│   ├── preprocessor.py            # Pipeline de limpieza y feature engineering
│   └── model_inference.py         # Carga de artefactos y lógica de estimación
├── main_batch.py                  # Orquestador del flujo por lotes
├── .gitignore
└── README.md
