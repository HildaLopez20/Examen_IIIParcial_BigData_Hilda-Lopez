#PROBLEMA 5 – Exportación segmentada

import pandas as pd
import os
import re


ventas = pd.read_csv("ventas.csv")


ventas["Cantidad"] = pd.to_numeric(ventas["Cantidad"], errors="coerce").fillna(0)
ventas["PrecioUnitario"] = pd.to_numeric(ventas["PrecioUnitario"], errors="coerce").fillna(0)
ventas["Total"] = pd.to_numeric(ventas["Total"], errors="coerce").fillna(0)

def limpiar_nombre(texto):
    
    texto = str(texto)
    texto = texto.strip()
    texto = re.sub(r'["\'<>:;?/\\|*]', "", texto)  
    texto = texto.replace(" ", "_")               
    return texto


ruta_base = "salidas"
os.makedirs(ruta_base, exist_ok=True)

productos_unicos = ventas["Producto"].unique()

resumen_global = []

for prod in productos_unicos:

    prod_limpio = limpiar_nombre(prod)
   
    ruta_producto = os.path.join(ruta_base, f"Producto={prod_limpio}")
    os.makedirs(ruta_producto, exist_ok=True)

    df_prod = ventas[ventas["Producto"] == prod]

    archivo_csv = os.path.join(ruta_producto, f"{prod_limpio}.csv")
    df_prod.to_csv(archivo_csv, index=False)

    total_ventas = df_prod["Total"].sum()
    cantidad = len(df_prod)
    precio_prom = df_prod["PrecioUnitario"].mean()

    archivo_resumen = os.path.join(ruta_producto, "resumen.txt")
    with open(archivo_resumen, "w") as f:
        f.write(f"Producto: {prod}\n")
        f.write(f"Total de ventas: {total_ventas:.2f}\n")
        f.write(f"Cantidad de registros: {cantidad}\n")
        f.write(f"Precio Unitario promedio: {precio_prom:.2f}\n")

    resumen_global.append({
        "Producto": prod,
        "TotalVentas": total_ventas,
        "CantidadRegistros": cantidad,
        "PrecioUnitarioProm": precio_prom
    })


df_global = pd.DataFrame(resumen_global)
df_global.to_csv(os.path.join(ruta_base, "resumen_global.csv"), index=False)

print("EXPORTACIÓN AVANZADA COMPLETADA")
print("Se generaron carpetas por producto en: salidas/")
print("Resumen global guardado en: salidas/resumen_global.csv")