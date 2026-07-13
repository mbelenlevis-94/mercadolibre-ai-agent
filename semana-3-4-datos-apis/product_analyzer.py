# PROJECT: PRODUCT ANALYZER
# Tema: Lectura de datos reales + Limpieza + Análisis con Pandas

# ════════════════════════════════════════
# PARTE 1: Cargar los datos
# ════════════════════════════════════════

import pandas as pd

print("🧠 Pensamiento [Product Analyzer]:")
print("   - Cargando archivo: Planilla_Lince_Limpia.xlsx")

df = pd.read_excel("semana-3-4-datos-apis/Planilla_Lince_Limpia.xlsx")
print(f"   - Filas cargadas: {len(df)} | Columnas: {list(df.columns)}")

# ════════════════════════════════════════
# PARTE 2: Limpieza (según lo planificado)
# ════════════════════════════════════════

# 2.1 Eliminar columnas 100% vacías (Cant., Total)
df = df.drop(columns=["Cant.", "Total"])
print("   - Columnas eliminadas: Cant., Total (100% sin datos)")

# 2.2 Corregir encoding roto en Turno
df["Turno"] = df["Turno"].replace({"Ma¤ana": "Mañana"})
print("   - Encoding corregido en columna Turno")

# 2.3 Corregir Grupo con las categorías reales confirmadas
df["Grupo"] = df["Grupo"].replace({
    "79": "ZAP-H",
    "83": "ZAP-K",
    "78": "ZAP-M"
})
print("   - Grupo corregido: 79→ZAP-H, 83→ZAP-K, 78→ZAP-M")

# ════════════════════════════════════════
# PARTE 3: Análisis — Operaciones por Grupo
# ════════════════════════════════════════

ventas_por_grupo = df["Grupo"].value_counts()

print(f"\n🧠 Pensamiento [Análisis por Grupo]:")
print(f"   - Total de operaciones analizadas: {len(df)}")
print(f"   - Grupo con más operaciones: {ventas_por_grupo.index[0]} ({ventas_por_grupo.iloc[0]} operaciones)")
print(f"   → Conclusión: el Top 5 de categorías con más movimiento es:")
print(ventas_por_grupo.head(5))

# ════════════════════════════════════════
# PARTE 4: Análisis — E-COM vs Vendedores físicos
# ════════════════════════════════════════

df["Canal"] = df["Vend."].apply(lambda x: "E-COM" if x == "E-COM" else "Vendedor físico")
comparacion_canal = df["Canal"].value_counts()

print(f"\n🧠 Pensamiento [Análisis por Canal]:")
print(f"   - Operaciones E-COM: {comparacion_canal.get('E-COM', 0)}")
print(f"   - Operaciones Vendedor físico: {comparacion_canal.get('Vendedor físico', 0)}")
porcentaje_ecom = (comparacion_canal.get('E-COM', 0) / len(df)) * 100
print(f"   → Conclusión: E-COM representa el {porcentaje_ecom:.1f}% de las operaciones totales")

# ════════════════════════════════════════
# PARTE 5: Guardar resultados
# ════════════════════════════════════════

df.to_csv("ventas_limpio.csv", index=False)
ventas_por_grupo.to_csv("resumen_por_grupo.csv")

print("\n✅ Archivos guardados: ventas_limpio.csv, resumen_por_grupo.csv")