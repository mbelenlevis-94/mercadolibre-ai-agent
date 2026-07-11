# RECOMMENDER API
# Proyecto integrador: Flask + SQLite + Machine Learning

import sqlite3
from datetime import datetime
from flask import Flask
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

# ════════════════════════════════════════
# PARTE 1: Entrenar el modelo (una sola vez al arrancar)
# ════════════════════════════════════════

def entrenar_modelo():
    datos_entrenamiento = [
        [50, 20], [45, 15], [60, 30],
        [8, 95], [5, 120], [10, 80],
        [30, 40], [25, 35],
        [6, 150], [55, 10],
    ]
    etiquetas_conocidas = [
        "NORMAL", "NORMAL", "NORMAL",
        "ALTA_ROTACION", "ALTA_ROTACION", "ALTA_ROTACION",
        "NORMAL", "NORMAL",
        "ALTA_ROTACION", "NORMAL"
    ]
    modelo = DecisionTreeClassifier(random_state=42)
    modelo.fit(datos_entrenamiento, etiquetas_conocidas)
    return modelo

modelo_entrenado = entrenar_modelo()

# ════════════════════════════════════════
# PARTE 2: Funciones de base de datos
# ════════════════════════════════════════

def buscar_producto(nombre):
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT stock, ventas_semana FROM productos WHERE nombre = ?", (nombre,))
    resultado = cursor.fetchone()
    conexion.close()
    return resultado

def guardar_recomendacion(nombre, prediccion):
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()
    fecha_actual = datetime.now().strftime("%d-%m-%Y %H:%M")
    cursor.execute(
        "INSERT INTO recomendaciones (producto_nombre, prediccion, fecha) VALUES (?, ?, ?)",
        (nombre, prediccion, fecha_actual)
    )
    conexion.commit()
    conexion.close()

# ════════════════════════════════════════
# PARTE 3: Rutas del servidor
# ════════════════════════════════════════

@app.route("/")
def inicio():
    return "🎯 Recommender API - Escribí /recomendar/<nombre_producto> para consultar"

@app.route("/recomendar/<nombre>")
def recomendar(nombre):
    nombre = nombre.lower()

    print(f"🧠 Pensamiento [Recommender API]:")
    print(f"   - Producto solicitado: {nombre}")

    datos_producto = buscar_producto(nombre)

    if datos_producto is None:
        print(f"   → Conclusión: producto no encontrado")
        return f"Producto '{nombre}' no encontrado", 404

    stock, ventas_semana = datos_producto
    print(f"   - Datos: stock={stock}, ventas_semana={ventas_semana}")

    prediccion = modelo_entrenado.predict([[stock, ventas_semana]])[0]
    print(f"   - Predicción: {prediccion}")

    guardar_recomendacion(nombre, prediccion)
    print(f"   → Conclusión: recomendación guardada")

    return (f"Producto: {nombre} | Stock: {stock} | Ventas/semana: {ventas_semana} "
            f"| Recomendación: {prediccion}")

@app.route("/historial")
def historial():
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT producto_nombre, prediccion, fecha FROM recomendaciones ORDER BY id DESC")
    filas = cursor.fetchall()
    conexion.close()

    resultado = "Historial de recomendaciones:\n"
    for nombre, prediccion, fecha in filas:
        resultado += f"- {nombre}: {prediccion} ({fecha})\n"
    return resultado

# ════════════════════════════════════════
# PARTE 4: Arrancar
# ════════════════════════════════════════

if __name__ == "__main__":
    app.run(debug=True)