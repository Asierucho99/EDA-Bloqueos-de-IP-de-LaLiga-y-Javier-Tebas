import pandas as pd
from src.io import cargar_datos
from src.cleaning import limpiar_proveedores
from src.features import crear_features_fecha
from src.utils import validar_columnas
from src.viz import (
    grafico_evolucion_diaria,
    grafico_heatmap_semana,
    grafico_horas_2mayo,
    grafico_proveedores_2mayo,
    grafico_top10_ips
)
from src import config

# 1. Cargar datos
print("Cargando datos...")
df = cargar_datos(config.RAW_PATH)

# 2. Validar columnas
print("Validando columnas...")
validar_columnas(df, config.COLUMNAS_ESPERADAS)

# 3. Limpiar datos
print("Limpiando datos...")
df = limpiar_proveedores(df)

# 4. Crear features
print("Creando features...")
df = crear_features_fecha(df)

# 5. Exportar
print("Exportando datos limpios...")
df.to_csv(config.OUT_PATH, index=False)

# 6. Visualizaciones
print("Generando visualizaciones...")
grafico_evolucion_diaria(df)
grafico_heatmap_semana(df)
grafico_horas_2mayo(df)
grafico_proveedores_2mayo(df)
grafico_top10_ips(df)

print("Pipeline completado con exito!")
print(f"Filas totales: {len(df)}")