import joblib

def generar_predicciones(X_procesado):
    modelo = joblib.load('models/modelo_retrasos_v2.pkl')
    return modelo.predict(X_procesado)