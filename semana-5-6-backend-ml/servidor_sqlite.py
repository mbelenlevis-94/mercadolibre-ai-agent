# EJERCICIO 2: SQLITE + FLASK
# Tema: Base de datos real conectada al servidor

import sqlite3
from flask import Flask

app = Flask(__name__)

# ════════════════════════════════════════
# PARTE 1: Crear la base de datos (se corre una sola vez)
# ════════════════════════════════════════

def inicializar_db():
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT UNIQUE,
            stock INTEGER,
            precio REAL
        )
    """)

    # Insertamos datos iniciales, solo si la tabla está vacía
    cursor.execute("SELECT COUNT(*) FROM productos")
    if cursor.fetchone()[0] == 0:
        productos_iniciales = [
            ("auriculares", 5, 25000),
            ("mouse", 50, 8000),
            ("teclado", 3, 15000),
        ]
        cursor.executemany("INSERT INTO productos (nombre, stock, precio) VALUES (?, ?, ?)",
                            productos_iniciales)

    conexion.commit()
    conexion.close()

# ════════════════════════════════════════
# PARTE 2: Rutas que consultan la base de datos
# ════════════════════════════════════════

@app.route("/producto/<nombre>")
def ver_producto(nombre):
    nombre = nombre.lower()
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT stock, precio FROM productos WHERE nombre = ?", (nombre,))
    resultado = cursor.fetchone()
    conexion.close()

    if resultado:
        stock, precio = resultado
        return f"Producto: {nombre} | Stock: {stock} | Precio: ${precio}"
    else:
        return f"Producto '{nombre}' no encontrado", 404

@app.route("/productos")
def listar_todos():
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT nombre, stock, precio FROM productos")
    filas = cursor.fetchall()
    conexion.close()

    resultado = "Catálogo completo (desde SQLite):\n"
    for nombre, stock, precio in filas:
        resultado += f"- {nombre}: stock {stock}, precio ${precio}\n"
    return resultado

# ════════════════════════════════════════
# PARTE 3: Arrancar
# ════════════════════════════════════════

if __name__ == "__main__":
    inicializar_db()
    app.run(debug=True)