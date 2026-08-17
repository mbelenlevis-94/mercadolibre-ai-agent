# inicializar_agente_db.py
import sqlite3

def inicializar_db():
    conexion = sqlite3.connect("semana-8-9-agentes/agentes.db")
    cursor = conexion.cursor()

    # Tabla de productos (reutilizamos estructura del Recommender API)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT UNIQUE,
            stock INTEGER,
            precio REAL
        )
    """)

    # Tabla de reclamos (nueva, para historial de clientes)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reclamos (
            id INTEGER PRIMARY KEY,
            cliente TEXT,
            reclamo TEXT,
            fecha TEXT
        )
    """)

    # Tabla de logs del agente
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agente_logs (
            id INTEGER PRIMARY KEY,
            pregunta TEXT, vuelta INTEGER, tool_usada TEXT,
            argumentos TEXT, resultado TEXT, fecha TEXT
        )
    """)

    # Datos iniciales de productos, solo si la tabla está vacía
    cursor.execute("SELECT COUNT(*) FROM productos")
    if cursor.fetchone()[0] == 0:
        productos_iniciales = [
            ("mouse", 50, 8000),
            ("teclado", 3, 15000),
            ("auriculares", 5, 25000),
        ]
        cursor.executemany("INSERT INTO productos (nombre, stock, precio) VALUES (?, ?, ?)", productos_iniciales)

    # Datos iniciales de reclamos, para simular un cliente reincidente
    cursor.execute("SELECT COUNT(*) FROM reclamos")
    if cursor.fetchone()[0] == 0:
        reclamos_iniciales = [
            ("cliente_123", "Producto llegó tarde", "2026-08-01"),
            ("cliente_123", "Sigo sin respuesta", "2026-08-03"),
        ]
        cursor.executemany("INSERT INTO reclamos (cliente, reclamo, fecha) VALUES (?, ?, ?)", reclamos_iniciales)

    conexion.commit()
    conexion.close()
    print("✅ Base de datos inicializada: productos, reclamos, agente_logs")

if __name__ == "__main__":
    inicializar_db()
