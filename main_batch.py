from src.data_handler import cargar_datos_crudos, guardar_predicciones
from src.preprocessor import limpiar_lote_diario
from src.model_inference import generar_predicciones

def main():
    print("1. Cargando lote de datos crudos...")
    df_crudo = cargar_datos_crudos('data/01_raw/lote_prueba.csv')
    
    print("2. Preprocesando datos para el modelo...")
    X_listo = limpiar_lote_diario(df_crudo)
    
    print("3. Ejecutando inferencia (v2)...")
    predicciones = generar_predicciones(X_listo)
    
    print("4. Guardando predicciones del día...")
    guardar_predicciones(df_crudo, predicciones, 'data/03_output/predicciones_del_dia.csv')
    
    print("\n¡Proceso Batch Finalizado con Éxito! Archivo generado en data/03_output/")

if __name__ == '__main__':
    main()