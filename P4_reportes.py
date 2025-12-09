#PROBLEMA 4 – Agrupaciones y reportes multinivel 

import pandas as pd

ventas = pd.read_csv("ventas.csv")

clientes = pd.read_csv(
    "clientes.csv",
    sep=r"\s{2,}",
    engine="python",
    header=None,
    names=["Cliente", "Ciudad", "Categoria_Cliente"]
)

productos = pd.read_csv(
    "productos.csv",
    sep=r"\s{2,}",
    engine="python",
    header=None,
    names=["Producto", "Categoria_Producto", "Impuesto"]
)

ventas["Cliente"] = ventas["Cliente"].astype(str)
clientes["Cliente"] = clientes["Cliente"].astype(str)

ventas["Producto"] = ventas["Producto"].astype(str)
productos["Producto"] = productos["Producto"].astype(str)


df = ventas.merge(clientes, on="Cliente", how="left")
df = df.merge(productos, on="Producto", how="left")

df["Cantidad"] = pd.to_numeric(df["Cantidad"], errors="coerce").fillna(0)
df["PrecioUnitario"] = pd.to_numeric(df["PrecioUnitario"], errors="coerce").fillna(0)
df["Total"] = pd.to_numeric(df["Total"], errors="coerce").fillna(0)


reporte = df.groupby(
    ["Cliente", "Producto", "Ciudad", "Categoria_Cliente"]
).agg(
    Total_Sum=("Total", "sum"),
    PrecioUnitario_Prom=("PrecioUnitario", "mean"),
    Compras_Cantidad=("Cantidad", "count")
).reset_index()


reporte_ordenado = reporte.sort_values(
    by=["Ciudad", "Total_Sum"],
    ascending=[True, False]
)

reporte_ordenado.to_csv("reporte_multinivel.csv", index=False)

ciudad_top = df.groupby("Ciudad")["Total"].sum().sort_values(ascending=False).idxmax()

variedad = df.groupby("Cliente")["Producto"].nunique()
cliente_variedad_top = variedad.sort_values(ascending=False).idxmax()

print(" REPORTE MULTINIVEL GENERADO CORRECTAMENTE")
print(f"Ciudad con mayor volumen total: {ciudad_top}")
print(f"Cliente con mayor variedad de productos: {cliente_variedad_top}")
print("Archivo exportado: reporte_multinivel.csv")