# AGENTE CON MÚLTIPLES TOOLS
# Tema: Function Calling avanzado — paralelo, cadena, y loop dinámico

import os
import sqlite3
from datetime import datetime
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
cliente = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# ════════════════════════════════════════
# PARTE 1: Las funciones reales (Tools)
# ════════════════════════════════════════

def registrar_log(pregunta, vuelta, tool_usada, argumentos, resultado):
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agente_logs (
            id INTEGER PRIMARY KEY,
            pregunta TEXT,
            vuelta INTEGER,
            tool_usada TEXT,
            argumentos TEXT,
            resultado TEXT,
            fecha TEXT
        )
    """)
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "INSERT INTO agente_logs (pregunta, vuelta, tool_usada, argumentos, resultado, fecha) VALUES (?, ?, ?, ?, ?, ?)",
        (pregunta, vuelta, tool_usada, str(argumentos), resultado, fecha_actual)
    )
    conexion.commit()
    conexion.close()

def consultar_stock(nombre_producto):
    try:
        conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT stock, precio FROM productos WHERE nombre = ?", (nombre_producto.lower(),))
        resultado = cursor.fetchone()
        conexion.close()

        if resultado:
            return f"Stock: {resultado[0]} unidades, Precio: ${resultado[1]}"
        else:
            return f"ERROR: el producto '{nombre_producto}' no existe en el inventario"

    except sqlite3.Error as error:
        return f"ERROR: no se pudo consultar la base de datos ({error})"


def producto_mas_barato_con_stock():
    try:
        conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT nombre, precio FROM productos WHERE stock > 0 ORDER BY precio ASC LIMIT 1")
        resultado = cursor.fetchone()
        conexion.close()

        if resultado:
            return f"Producto más barato con stock: {resultado[0]}, precio: ${resultado[1]}"
        else:
            return "ERROR: no hay productos con stock disponible en este momento"

    except sqlite3.Error as error:
        return f"ERROR: no se pudo consultar la base de datos ({error})"


def calcular_descuento(tipo_cliente, producto):
    try:
        descuentos_base = {"frecuente": 15, "nuevo": 0, "vip": 25}

        if tipo_cliente.lower() not in descuentos_base:
            return f"ERROR: tipo de cliente '{tipo_cliente}' no reconocido. Debe ser: frecuente, nuevo o vip"

        porcentaje = descuentos_base[tipo_cliente.lower()]

        if producto.lower() == "mouse":
            porcentaje += 5

        return f"Descuento aplicable para {producto}: {porcentaje}%"

    except Exception as error:
        return f"ERROR: no se pudo calcular el descuento ({error})"

# ════════════════════════════════════════
# PARTE 2: Descripción de las 3 Tools para Claude
# ════════════════════════════════════════

herramientas = [
    {
        "name": "consultar_stock",
        "description": "Consulta el stock y precio de un producto específico por nombre",
        "input_schema": {
            "type": "object",
            "properties": {
                "nombre_producto": {"type": "string", "description": "Nombre del producto"}
            },
            "required": ["nombre_producto"]
        }
    },
    {
        "name": "producto_mas_barato_con_stock",
        "description": "Encuentra el producto con menor precio que tenga stock disponible",
        "input_schema": {"type": "object", "properties": {}}
    },
{
    "name": "calcular_descuento",
    "description": "Calcula el descuento según tipo de cliente Y el producto específico",
    "input_schema": {
        "type": "object",
        "properties": {
            "tipo_cliente": {
                "type": "string",
                "description": "Tipo de cliente. Debe ser EXACTAMENTE una de estas 3 opciones: 'frecuente', 'nuevo', o 'vip'. No uses otras palabras ni frases."
            },
            "producto": {"type": "string", "description": "Nombre del producto sobre el que se calcula el descuento"}
        },
        "required": ["tipo_cliente", "producto"]
    }
}
]

# ════════════════════════════════════════
# PARTE 3: Función que ejecuta la tool que Claude pidió
# ════════════════════════════════════════

def ejecutar_tool(nombre_tool, argumentos):
    if nombre_tool == "consultar_stock":
        return consultar_stock(argumentos["nombre_producto"])
    elif nombre_tool == "producto_mas_barato_con_stock":
        return producto_mas_barato_con_stock()
    elif nombre_tool == "calcular_descuento":
        return calcular_descuento(argumentos["tipo_cliente"], argumentos["producto"])
    return "Tool no reconocida"

# ════════════════════════════════════════
# PARTE 4: El loop del agente (mientras Claude pida tools, seguimos)
# ════════════════════════════════════════

def ejecutar_agente(mensaje_usuario):
    historial = [{"role": "user", "content": mensaje_usuario}]
    print(f"🧠 Pensamiento [Agente]:")
    print(f"   - Pregunta: '{mensaje_usuario}'")

    vuelta = 1
    while True:
        respuesta = cliente.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=500,
            tools=herramientas,
            messages=historial
        )

        print(f"\n   Vuelta {vuelta} — stop_reason: {respuesta.stop_reason}")

        if respuesta.stop_reason != "tool_use":
            print(f"\n✅ Respuesta final del agente:")
            print(respuesta.content[0].text)
            registrar_log(mensaje_usuario, vuelta, "N/A", "N/A", respuesta.content[0].text)
            return respuesta.content[0].text

        historial.append({"role": "assistant", "content": respuesta.content})

        resultados_tools = []
        for bloque in respuesta.content:
            if bloque.type == "tool_use":
                print(f"   - Tool pedida: {bloque.name}({bloque.input})")
                resultado = ejecutar_tool(bloque.name, bloque.input)
                print(f"   - Resultado: {resultado}")

                # LÍNEA NUEVA: guardamos este paso en el log
                registrar_log(mensaje_usuario, vuelta, bloque.name, bloque.input, resultado)

                resultados_tools.append({
                    "type": "tool_result",
                    "tool_use_id": bloque.id,
                    "content": resultado
                })

        historial.append({"role": "user", "content": resultados_tools})
        vuelta += 1

# ════════════════════════════════════════
# PARTE 5: Probar con el caso difícil
# ════════════════════════════════════════

ejecutar_agente("Quiero comprar el producto más barato que tengas en stock, con mi descuento de cliente frecuente aplicado")
