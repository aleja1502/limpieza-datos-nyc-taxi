import pandas as pd
from limpieza_taxis import eliminar_duplicados, imputar_nulos, detectar_outliers_iqr

df = pd.read_parquet("data/yellow_tripdata_2025-09.parquet")

# 1️⃣ Eliminar duplicados
df = eliminar_duplicados(df)

# 2️⃣ Imputar nulos en columnas numéricas reales
columnas_numericas = [
    "fare_amount",
    "trip_distance",
    "total_amount",
    "passenger_count"
]

df = imputar_nulos(df, columnas_numericas, estrategia="mediana")

# 3️⃣ Detectar outliers
outliers_fare = detectar_outliers_iqr(df, "fare_amount")

# 4️⃣ Crear columna de estado
df["outlier_fare"] = outliers_fare

print(df["outlier_fare"].value_counts())
