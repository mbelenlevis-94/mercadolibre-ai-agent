# AJUSTE DE BASE DE DATOS
# Tema: Agregar columna ventas_semana + tabla recomendaciones

import sqlite3

conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
cursor = conexion.cursor()

print("🧠 Pensamiento [Ajuste de Base de Datos]:")

# ════════════════════════════════════════
# PARTE 1: Agregar columna ventas_semana a productos
# ════════════════════════════════════════

try:
    cursor.execute("ALTER TABLE productos ADD COLUMN ventas_semana INTEGER DEFAULT 0")
    print("   - Columna 'ventas_semana' agregada a la tabla productos")
except sqlite3.OperationalError:
    print("   - La columna 'ventas_semana' ya existía (sin cambios)")

# ════════════════════════════════════════
# PARTE 2: Cargar datos de ventas_semana para los productos existentes
# ════════════════════════════════════════

ventas_por_producto = {
    "auriculares": 95,
    "mouse": 20,
    "teclado": 15,
}

for nombre, ventas in ventas_por_producto.items():
    cursor.execute("UPDATE productos SET ventas_semana = ? WHERE nombre = ?", (ventas, nombre))

print(f"   - Datos de ventas_semana actualizados para {len(ventas_por_producto)} productos")

# ════════════════════════════════════════
# PARTE 3: Crear tabla de recomendaciones
# ════════════════════════════════════════

cursor.execute("""
    CREATE TABLE IF NOT EXISTS recomendaciones (
        id INTEGER PRIMARY KEY,
        producto_nombre TEXT,
        prediccion TEXT,
        fecha TEXT
    )
""")
print("   - Tabla 'recomendaciones' creada (o ya existente)")

conexion.commit()
conexion.close()

print("   → Conclusión: base de datos lista para el Recommender API")