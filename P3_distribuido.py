#PROBLEMA 3 – Procesamiento distribuido simulado (chunks + reduce) 

import pandas as pd
from collections import defaultdict

chunksize = 1000
total_global = 0
ventas_producto = defaultdict(float)
contribuciones = []

num_chunk = 0

for chunk in pd.read_csv("ventas.csv", chunksize=chunksize):
    num_chunk += 1
    chunk['Total'] = pd.to_numeric(chunk['Total'], errors='coerce').fillna(0)

    def calcular_impuesto(total):
        if total < 5000:
            return total * 0.10
        elif total <= 20000:
            return total * 0.15
        else:
            return total * 0.18

    chunk['Impuesto'] = chunk['Total'].apply(calcular_impuesto)
    chunk['Total_Final'] = chunk['Total'] + chunk['Impuesto']

    suma_chunk = chunk['Total_Final'].sum()
    total_global += suma_chunk
    contribuciones.append((num_chunk, suma_chunk))

    for prod, total in chunk.groupby('Producto')['Total_Final'].sum().items():
        ventas_producto[prod] += total

print("Total Final Global:", total_global)
print("\nTop 5 productos más vendidos:")
print(sorted(ventas_producto.items(), key=lambda x: x[1], reverse=True)[:5])

print("\nChunk con mayor contribución:")
print(max(contribuciones, key=lambda x: x[1]))
