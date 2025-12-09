#PROBLEMA 1 – Limpieza avanzada e integración de datos 
import pandas as pd

# 1. Leer archivos
ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("clientes.csv")
productos = pd.read_csv("productos.csv")

filas_iniciales = len(ventas)

# 2. Eliminar filas donde el producto no exista en productos.csv
ventas = ventas[ventas["Producto"].isin(productos["Producto"])]

# 3. Eliminar filas donde el cliente no exista en clientes.csv
ventas = ventas[ventas["Cliente"].isin(clientes["Cliente"])]

# 4. Corrección de tipos de datos
for col in ["Cantidad", "PrecioUnitario", "Total"]:
    ventas[col] = pd.to_numeric(ventas[col], errors="coerce")
    promedio = ventas[col].mean()
    ventas[col] = ventas[col].fillna(promedio)

# 5. Integración de datos
ventas = ventas.merge(clientes, on="Cliente", how="left")
ventas = ventas.merge(productos, on="Producto", how="left")

# 6. Resultados finales
filas_finales = len(ventas)
rechazadas = filas_iniciales - filas_finales

print("Filas iniciales:", filas_iniciales)
print("Filas rechazadas:", rechazadas)
print("Filas finales:", filas_finales)

print("\nPrimeras 10 filas del DataFrame final:\n")
print(ventas.head(10))

# Guardar archivo integrado
ventas.to_csv("ventas_integradas.csv", index=False)

print("\nArchivo 'ventas_integradas.csv' generado correctamente.")

