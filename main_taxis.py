from typing import Literal
import pandas as pd

# ===============================
# Tipos
# ===============================
EstadoDato = Literal['valido', 'outlier_severo', 'outlier_leve', 'error']

def clasificar_observacion(obs: dict) -> EstadoDato:
    match obs:
        case {'valor': None} | {}:
            return 'error'
        case {'z_score': z} if abs(z) > 3:
            return 'outlier_severo'
        case {'z_score': z} if abs(z) > 2:
            return 'outlier_leve'
        case _:
            return 'valido'

# ===============================
# Carga de datos NYC Taxi
# ===============================
df = pd.read_parquet("data/yellow_tripdata_2025-09.parquet")

columna = "fare_amount"

# Filtrado mínimo lógico (datos obviamente erróneos)
df = df[df[columna].notna()]
df = df[df[columna] >= 0]

# ===============================
# Z-score
# ===============================
media = df[columna].mean()
desv = df[columna].std()

df["z_score"] = (df[columna] - media) / desv

def clasificar_fila(row):
    if pd.isna(row[columna]):
        obs = {'valor': None}
    else:
        obs = {'z_score': row['z_score']}
    return clasificar_observacion(obs)

df["estado_dato"] = df.apply(clasificar_fila, axis=1)

print(df[[columna, "z_score", "estado_dato"]].head())
print(df["estado_dato"].value_counts())
