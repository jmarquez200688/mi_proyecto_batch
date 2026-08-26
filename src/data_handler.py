import pandas as pd
import os

def cargar_datos_crudos(ruta_archivo):
    return pd.read_csv(ruta_archivo)

def guardar_predicciones(df_original, predicciones, ruta_salida):
    # Hacemos una copia para no alterar el original
    df_final = df_original.copy()
    
    # Agregamos la columna inteligente
    df_final['alerta_retraso'] = predicciones
    
    # Crear la ruta si no existe y guardar
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    df_final.to_csv(ruta_salida, index=False)