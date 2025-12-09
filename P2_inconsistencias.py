#PROBLEMA 2 – Detección de inconsistencias y métricas avanzadas

import pandas as pd


# 1. Leer archivo
df = pd.read_csv("ventas.csv")

# 2. Asegurar tipos numéricos (ajustado a tus columnas reales)
df["Cantidad"] = pd.to_numeric(df["Cantidad"], errors="coerce")
df["PrecioUnitario"] = pd.to_numeric(df["PrecioUnitario"], errors="coerce")
df["Total"] = pd.to_numeric(df["Total"], errors="coerce")

# 3. Calcular Subtotal
df["Subtotal"] = df["Cantidad"] * df["PrecioUnitario"]

# 4. Calcular Error Relativo
df["Error_Relativo"] = abs(df["Subtotal"] - df["Total"]) / df["Subtotal"]

# 5. Detectar inconsistencias (> 5%)
inconsistencias = df[df["Error_Relativo"] > 0.05]

# 6. Exportar inconsistencias
inconsistencias.to_csv("inconsistencias.csv", index=False)

# 7. Mostrar métricas
print("Total de registros inconsistentes:", len(inconsistencias))
print("Promedio del error relativo:", inconsistencias["Error_Relativo"].mean())

print("\nProducto con más inconsistencias:")
print(inconsistencias["Producto"].value_counts().head(1))

print("\nArchivo 'inconsistencias.csv' generado correctamente.")
