# EJERCICIO: REPORTE INTEGRADO
# Tema: Combinar múltiples fuentes de datos (Excel + API) en un solo análisis

import pandas as pd
import requests

# ════════════════════════════════════════
# PARTE 1: Fuente 1 — Excel (ventas reales)
# ════════════════════════════════════════

def analizar_excel(ruta_archivo):
    print("🧠 Pensamiento [Fuente 1: Excel]:")
    print(f"   - Cargando: {ruta_archivo}")

    df = pd.read_excel(ruta_archivo)
    df = df.drop(columns=["Cant.", "Total"])
    df["Turno"] = df["Turno"].replace({"Ma¤ana": "Mañana"})
    df["Grupo"] = df["Grupo"].replace({"79": "ZAP-H", "83": "ZAP-K", "78": "ZAP-M"})

    grupo_top = df["Grupo"].value_counts().idxmax()
    total_operaciones = len(df)

    print(f"   - Operaciones totales: {total_operaciones}")
    print(f"   → Conclusión: categoría líder = {grupo_top}")

    return {
        "fuente": "Excel (ventas reales)",
        "total_registros": total_operaciones,
        "dato_clave": f"Categoría líder: {grupo_top}"
    }


# ════════════════════════════════════════
# PARTE 2: Fuente 2 — API (catálogo externo)
# ════════════════════════════════════════

def analizar_api(url):
    print("\n🧠 Pensamiento [Fuente 2: API]:")
    print(f"   - Consultando: {url}")

    try:
        respuesta = requests.get(url, timeout=5)
        respuesta.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"   → Conclusión: FALLO ({error})")
        return {"fuente": "API", "total_registros": 0, "dato_clave": "No disponible"}

    datos = respuesta.json()
    df = pd.DataFrame(datos)

    precio_promedio = df["price"].mean()
    total_productos = len(df)

    print(f"   - Productos totales: {total_productos}")
    print(f"   → Conclusión: precio promedio = ${precio_promedio:.2f}")

    return {
        "fuente": "API (catálogo externo)",
        "total_registros": total_productos,
        "dato_clave": f"Precio promedio: ${precio_promedio:.2f}"
    }


# ════════════════════════════════════════
# PARTE 3: Reporte integrado (combina ambas fuentes)
# ════════════════════════════════════════

resultado_excel = analizar_excel("semana-3-4-datos-apis/Planilla_Lince_Limpia.xlsx")
resultado_api = analizar_api("https://fakestoreapi.com/products")

print("\n🧠 Pensamiento [Reporte Integrado]:")
print("   - Combinando resultados de 2 fuentes distintas en un solo reporte")

reporte_final = pd.DataFrame([resultado_excel, resultado_api])

print(f"\n📊 REPORTE FINAL:")
print(reporte_final.to_string(index=False))

# ════════════════════════════════════════
# PARTE 4: Guardar reporte consolidado
# ════════════════════════════════════════

reporte_final.to_csv("semana-3-4-datos-apis/reporte_integrado.csv", index=False)
print("\n✅ Reporte guardado: reporte_integrado.csv")