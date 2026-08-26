import pandas as pd
import joblib
import os

def limpiar_lote_diario(df):
    df_clean = df.copy()
    
    # 1. Fechas y Estacionalidad
    df_clean['order_purchase_timestamp'] = pd.to_datetime(df_clean['order_purchase_timestamp'])
    df_clean['mes_compra'] = df_clean['order_purchase_timestamp'].dt.month
    df_clean['dia_semana_compra'] = df_clean['order_purchase_timestamp'].dt.dayofweek
    
    # 2. Inyectar la Inteligencia del Vendedor
    ruta_reputacion = 'data/02_processed/reputacion_vendedores.csv'
    if os.path.exists(ruta_reputacion):
        reputacion = pd.read_csv(ruta_reputacion)
        
        # --- EL PARCHE DE SEGURIDAD ---
        # Si el lote crudo ya trae esta columna por accidente (como nuestro lote de prueba), 
        # la eliminamos para evitar que Pandas cree las columnas _x e _y
        if 'pct_retraso_vendedor' in df_clean.columns:
            df_clean = df_clean.drop(columns=['pct_retraso_vendedor'])
        # ------------------------------
        
        # Unimos el historial con los datos del día usando el seller_id
        df_clean = df_clean.merge(reputacion, on='seller_id', how='left')
        
        # Si un vendedor es completamente nuevo hoy, le ponemos 0% de probabilidad de retraso
        df_clean['pct_retraso_vendedor'] = df_clean['pct_retraso_vendedor'].fillna(0.0)
    else:
        # Respaldo de emergencia
        df_clean['pct_retraso_vendedor'] = 0.0 
        
    # 3. Selección y Dummies
    cols_base = ['customer_zip_code_prefix', 'customer_state', 'price', 
                 'freight_value', 'mes_compra', 'dia_semana_compra', 'pct_retraso_vendedor']
    
    X = df_clean[cols_base].copy()
    X = pd.get_dummies(X, columns=['customer_state'], drop_first=True, dtype=int)
    
    # 4. Alinear columnas con la memoria exacta del modelo
    modelo = joblib.load('models/modelo_retrasos_v2.pkl')
    columnas_esperadas = modelo.feature_names_in_
    
    # Rellenamos con 0 los estados de Brasil que no vengan en las compras de hoy
    for col in columnas_esperadas:
        if col not in X.columns:
            X[col] = 0
            
    # Ordenamos exactamente igual que en la Fase 2
    X = X[columnas_esperadas]
    
    # 5. Escalar solo las variables numéricas
    scaler = joblib.load('models/scaler_v2.pkl')
    cols_num = ['customer_zip_code_prefix', 'price', 'freight_value', 
                'mes_compra', 'dia_semana_compra', 'pct_retraso_vendedor']
    
    X[cols_num] = scaler.transform(X[cols_num])
    
    return X