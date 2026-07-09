# EJERCICIO 1: SERVIDOR FLASK BÁSICO
# Tema: Rutas, parámetros de URL, métodos HTTP

# ════════════════════════════════════════
# PARTE 1: Configuración inicial
# ════════════════════════════════════════

from flask import Flask

app = Flask(__name__)

# Simulamos un mini catálogo (después esto vendrá de una base de datos real)
productos_simulados = {
    "auriculares": {"stock": 5, "precio": 25000},
    "mouse": {"stock": 50, "precio": 8000},
    "teclado": {"stock": 3, "precio": 15000},
}

# ════════════════════════════════════════
# PARTE 2: Rutas del servidor
# ════════════════════════════════════════

@app.route("/")
def inicio():
    return "🎯 Servidor de Inventario MELI - Escribí /producto/<nombre> para consultar"

@app.route("/producto/<nombre>")
def ver_producto(nombre):
    nombre = nombre.lower()

    if nombre in productos_simulados:
        info = productos_simulados[nombre]
        return f"Producto: {nombre} | Stock: {info['stock']} | Precio: ${info['precio']}"
    else:
        return f"Producto '{nombre}' no encontrado", 404
    
@app.route("/producto/<nombre>/precio")
def ver_precio(nombre):
    nombre = nombre.lower()
    if nombre in productos_simulados:
        precio = productos_simulados[nombre]["precio"]
        return f"Precio de {nombre}: ${precio}"
    else:
        return f"Producto '{nombre}' no encontrado", 404

@app.route("/productos")
def listar_todos():
    resultado = "Catálogo completo:\n"
    for nombre, info in productos_simulados.items():
        resultado += f"- {nombre}: stock {info['stock']}, precio ${info['precio']}\n"
    return resultado

    
# ════════════════════════════════════════
# PARTE 3: Arrancar el servidor
# ════════════════════════════════════════

if __name__ == "__main__":
    app.run(debug=True)