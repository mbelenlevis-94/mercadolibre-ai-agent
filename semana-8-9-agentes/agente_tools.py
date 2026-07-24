# PRIMER AGENTE CON TOOLS
# Tema: Claude decide cuándo consultar el inventario real

import os
import sqlite3
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
cliente = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# ════════════════════════════════════════
# PARTE 1: La función real (Tool)
# ════════════════════════════════════════

def consultar_stock(nombre_producto):
    conexion = sqlite3.connect("semana-5-6-backend-ml/inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT stock, precio FROM productos WHERE nombre = ?", (nombre_producto.lower(),))
    resultado = cursor.fetchone()
    conexion.close()

    if resultado:
        return f"Stock: {resultado[0]} unidades, Precio: ${resultado[1]}"
    else:
        return "Producto no encontrado en el inventario"

# ════════════════════════════════════════
# PARTE 2: Descripción de la Tool para Claude
# ════════════════════════════════════════

herramientas = [
    {
        "name": "consultar_stock",
        "description": "Consulta el stock y precio disponible de un producto por su nombre",
        "input_schema": {
            "type": "object",
            "properties": {
                "nombre_producto": {
                    "type": "string",
                    "description": "El nombre del producto a consultar, ej: mouse, teclado"
                }
            },
            "required": ["nombre_producto"]
        }
    }
]

# ════════════════════════════════════════
# PARTE 3: Primera llamada — Claude decide si usar la tool
# ════════════════════════════════════════

mensaje_usuario = "¿Tenés stock de teclado?"

print("🧠 Pensamiento [Agente]:")
print(f"   - Mensaje del usuario: '{mensaje_usuario}'")

respuesta = cliente.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=200,
    tools=herramientas,
    messages=[
        {"role": "user", "content": mensaje_usuario}
    ]
)

print(f"   - Claude quiere usar una tool: {respuesta.stop_reason == 'tool_use'}")

# ════════════════════════════════════════
# PARTE 4: Ejecutar la tool que Claude pidió, y responder
# ════════════════════════════════════════

if respuesta.stop_reason == "tool_use":
    for bloque in respuesta.content:
        if bloque.type == "tool_use":
            nombre_tool = bloque.name
            argumentos = bloque.input
            print(f"   - Tool solicitada: {nombre_tool}({argumentos})")

            if nombre_tool == "consultar_stock":
                resultado_tool = consultar_stock(argumentos["nombre_producto"])
                print(f"   - Resultado de la tool: {resultado_tool}")

            # Le devolvemos el resultado a Claude para que arme la respuesta final
            respuesta_final = cliente.messages.create(
                model="claude-sonnet-4-5",
                max_tokens=200,
                tools=herramientas,
                messages=[
                    {"role": "user", "content": mensaje_usuario},
                    {"role": "assistant", "content": respuesta.content},
                    {"role": "user", "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": bloque.id,
                            "content": resultado_tool
                        }
                    ]}
                ]
            )

            print(f"\n✅ Respuesta final del agente:")
            print(respuesta_final.content[0].text)