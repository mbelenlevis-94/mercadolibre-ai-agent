# PRUEBA DE CONEXIÓN - Claude API
# Tema: Primera llamada real, autenticación con variable de entorno

import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Carga las variables del archivo .env
load_dotenv()

cliente = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

respuesta = cliente.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=100,
    messages=[
        {"role": "user", "content": "Decime en una sola oración qué es un DataFrame de Pandas"}
    ]
)

print("🧠 Pensamiento [Prueba de conexión]:")
print(f"   - Modelo usado: claude-sonnet-4-5")
print(f"   - Pregunta enviada: '¿Qué es un DataFrame de Pandas?'")
print(f"\nRespuesta de Claude:")
print(respuesta.content[0].text)