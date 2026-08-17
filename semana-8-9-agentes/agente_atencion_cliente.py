# agente_atencion_cliente.py
# PROYECTO FINAL: Full-Stack AI Agent for Product Discovery - MELI Style

import os
import sqlite3
from datetime import datetime
from dotenv import load_dotenv
from anthropic import Anthropic
from flask import Flask, request

load_dotenv()
cliente = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
app = Flask(__name__)
app.json.ensure_ascii = False

DB_PATH = "semana-8-9-agentes/agentes.db"

# ════════════════════════════════════════
# PARTE 1: Las 3 Tools (funciones reales)
# ════════════════════════════════════════

def consultar_stock(nombre_producto):
    try:
        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        cursor.execute("SELECT stock, precio FROM productos WHERE nombre = ?", (nombre_producto.lower(),))
        resultado = cursor.fetchone()
        conexion.close()
        if resultado:
            return f"Stock: {resultado[0]} unidades, Precio: ${resultado[1]}"
        return f"ERROR: el producto '{nombre_producto}' no existe en el inventario"
    except sqlite3.Error as error:
        return f"ERROR: no se pudo consultar la base de datos ({error})"


def calcular_descuento(tipo_cliente, producto, precio):
    try:
        descuentos_base = {"frecuente": 15, "nuevo": 0, "vip": 25}
        if tipo_cliente.lower() not in descuentos_base:
            return f"ERROR: tipo de cliente '{tipo_cliente}' no reconocido. Debe ser: frecuente, nuevo o vip"

        porcentaje = descuentos_base[tipo_cliente.lower()]
        descuento_pesos = precio * (porcentaje / 100)

        TOPE_MAXIMO = 3000
        if descuento_pesos > TOPE_MAXIMO:
            return f"Descuento para {producto}: ${TOPE_MAXIMO} (tope máximo aplicado, en vez de {porcentaje}%)"

        return f"Descuento para {producto}: {porcentaje}% (${descuento_pesos:.0f} sobre ${precio})"
    except Exception as error:
        return f"ERROR: no se pudo calcular el descuento ({error})"


def consultar_historial_reclamos(cliente_id, reclamo_nuevo=""):
    try:
        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        cursor.execute("SELECT COUNT(*) FROM reclamos WHERE cliente = ?", (cliente_id,))
        cantidad_reclamos = cursor.fetchone()[0]
        conexion.close()

        PALABRAS_CRITICAS = ["reembolso", "estafa", "urgente"]
        palabras_detectadas = [p for p in PALABRAS_CRITICAS if p in reclamo_nuevo.lower()]
        es_reincidente = cantidad_reclamos >= 3

        if palabras_detectadas or es_reincidente:
            return f"Cliente {cliente_id}: CRÍTICO ({cantidad_reclamos} reclamos previos, palabras detectadas: {palabras_detectadas})"
        return f"Cliente {cliente_id}: {cantidad_reclamos} reclamos previos, no crítico"
    except sqlite3.Error as error:
        return f"ERROR: no se pudo consultar el historial ({error})"

# ════════════════════════════════════════
# PARTE 2: Descripción de las Tools para Claude
# ════════════════════════════════════════

herramientas = [
    {
        "name": "consultar_stock",
        "description": "Consulta el stock y precio disponible de un producto por su nombre",
        "input_schema": {
            "type": "object",
            "properties": {
                "nombre_producto": {"type": "string", "description": "Nombre del producto, ej: mouse, teclado"}
            },
            "required": ["nombre_producto"]
        }
    },
    {
        "name": "calcular_descuento",
        "description": "Calcula el descuento en pesos según tipo de cliente, producto y su precio. Aplica un tope máximo de $3000 de descuento.",
        "input_schema": {
            "type": "object",
            "properties": {
                "tipo_cliente": {
                    "type": "string",
                    "description": "Debe ser EXACTAMENTE: 'frecuente', 'nuevo', o 'vip'. No usar otras palabras."
                },
                "producto": {"type": "string", "description": "Nombre del producto"},
                "precio": {"type": "number", "description": "Precio del producto en pesos, obtenido previamente con consultar_stock"}
            },
            "required": ["tipo_cliente", "producto", "precio"]
        }
    },
    {
        "name": "consultar_historial_reclamos",
        "description": "Consulta si un cliente tiene reclamos previos y si su situación es crítica",
        "input_schema": {
            "type": "object",
            "properties": {
                "cliente_id": {"type": "string", "description": "Identificador del cliente, ej: cliente_123"},
                "reclamo_nuevo": {"type": "string", "description": "Texto del reclamo actual, si lo hay (opcional)"}
            },
            "required": ["cliente_id"]
        }
    }
]

# ════════════════════════════════════════
# PARTE 3: Logging
# ════════════════════════════════════════

def registrar_log(pregunta, vuelta, tool_usada, argumentos, resultado):
    conexion = sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "INSERT INTO agente_logs (pregunta, vuelta, tool_usada, argumentos, resultado, fecha) VALUES (?, ?, ?, ?, ?, ?)",
        (pregunta, vuelta, tool_usada, str(argumentos), resultado, fecha_actual)
    )
    conexion.commit()
    conexion.close()

# ════════════════════════════════════════
# PARTE 4: Ejecutor de tools + Agente con loop
# ════════════════════════════════════════

def ejecutar_tool(nombre_tool, argumentos):
    if nombre_tool == "consultar_stock":
        return consultar_stock(argumentos["nombre_producto"])
    elif nombre_tool == "calcular_descuento":
        return calcular_descuento(argumentos["tipo_cliente"], argumentos["producto"], argumentos["precio"])
    elif nombre_tool == "consultar_historial_reclamos":
        return consultar_historial_reclamos(argumentos["cliente_id"], argumentos.get("reclamo_nuevo", ""))
    return "ERROR: tool no reconocida"


def ejecutar_agente(mensaje_usuario):
    historial = [{"role": "user", "content": mensaje_usuario}]
    print(f"🧠 Pensamiento [Agente Atención al Cliente]:")
    print(f"   - Pregunta: '{mensaje_usuario}'")

    vuelta = 1
    while True:
        respuesta = cliente.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=500,
            system="Sos un agente de atención al cliente de MELI. Sé cordial, claro y directo.",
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
                registrar_log(mensaje_usuario, vuelta, bloque.name, bloque.input, resultado)
                resultados_tools.append({
                    "type": "tool_result",
                    "tool_use_id": bloque.id,
                    "content": resultado
                })

        historial.append({"role": "user", "content": resultados_tools})
        vuelta += 1

# ════════════════════════════════════════
# PARTE 5: Rutas Flask que exponen el agente
# ════════════════════════════════════════

@app.route("/")
def inicio():
    return "🎯 Agente de Atención al Cliente MELI - POST a /consultar con {'mensaje': '...'}"

@app.route("/consultar", methods=["POST"])
def consultar():
    datos = request.json
    if not datos or "mensaje" not in datos:
        return {"error": "Falta el campo 'mensaje' en el pedido"}, 400
    respuesta = ejecutar_agente(datos["mensaje"])
    return {"respuesta": respuesta}

# ════════════════════════════════════════
# PARTE 6: Arrancar el servidor
# ════════════════════════════════════════

if __name__ == "__main__":
    app.run(debug=True)