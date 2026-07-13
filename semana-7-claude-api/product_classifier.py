# PRODUCT CLASSIFIER WITH CLAUDE
# Tema: Clasificación de productos reales usando lenguaje natural

import os
import pandas as pd
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
cliente = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# ════════════════════════════════════════
# PARTE 1: Cargar una muestra de productos reales
# ════════════════════════════════════════

df = pd.read_excel("semana-3-4-datos-apis/Planilla_Lince_Limpia.xlsx")
df["Grupo"] = df["Grupo"].replace({"79": "ZAP-H", "83": "ZAP-K", "78": "ZAP-M"})

# Tomamos una muestra de 5 productos únicos para no gastar de más
muestra = df[["Descripción", "Grupo"]].drop_duplicates(subset="Descripción").head(5)

print("🧠 Pensamiento [Product Classifier]:")
print(f"   - Productos a clasificar: {len(muestra)}")

# ════════════════════════════════════════
# PARTE 2: Función que clasifica un producto con Claude
# ════════════════════════════════════════

def clasificar_producto(descripcion):
    respuesta = cliente.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=20,
        system="Sos un clasificador de productos de indumentaria y calzado. "
               "Respondé SOLO con una palabra: Calzado, Ropa, o Accesorios. "
               "No expliques, no agregues nada más.",
        messages=[
            {"role": "user", "content": f"Clasificá este producto: '{descripcion}'"}
        ]
    )
    return respuesta.content[0].text.strip()

# ════════════════════════════════════════
# PARTE 3: Clasificar cada producto y comparar con la categoría real
# ════════════════════════════════════════

resultados = []

for _, fila in muestra.iterrows():
    descripcion = fila["Descripción"]
    grupo_real = fila["Grupo"]

    clasificacion_claude = clasificar_producto(descripcion)

    print(f"\n🧠 Pensamiento [Clasificando]:")
    print(f"   - Producto: {descripcion}")
    print(f"   - Grupo real (Excel): {grupo_real}")
    print(f"   - Clasificación de Claude: {clasificacion_claude}")

    resultados.append({
        "descripcion": descripcion,
        "grupo_real": grupo_real,
        "clasificacion_claude": clasificacion_claude
    })

# ════════════════════════════════════════
# PARTE 4: Guardar resultados
# ════════════════════════════════════════

df_resultados = pd.DataFrame(resultados)
df_resultados.to_csv("semana-7-claude-api/clasificacion_claude.csv", index=False)
print(f"\n✅ Resultados guardados: clasificacion_claude.csv")
def clasificar_producto_v2(descripcion):
    respuesta = cliente.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=20,
        system="""Sos un clasificador de productos de indumentaria deportiva de una tienda argentina.
Categorías posibles: Calzado, Pantalón, Campera, Remera, Gorra, Accesorios, Otro.

Ejemplos:
- "ZAPA CRISIS SS XKSG DC" → Calzado
- "PANTA RIPPA CHARGE GRIS RU" → Pantalón
- "CAMP PRUFFEN SERIE 2 RUSTY" → Campera
- "GORRA 59FIFTY PADRES NEW" → Gorra

Respondé SOLO con la categoría, una palabra.""",
        messages=[
            {"role": "user", "content": f"Clasificá: '{descripcion}'"}
        ]
    )
    return respuesta.content[0].text.strip()

# Reprobamos el caso que había fallado
resultado_v2 = clasificar_producto_v2("CAMP PRUFFEN SERIE 2 RUSTY")
print(f"🧠 Pensamiento [Iteración v2]:")
print(f"   - Producto: CAMP PRUFFEN SERIE 2 RUSTY")
print(f"   - Clasificación v1 (sin ejemplos): Calzado ❌")
print(f"   - Clasificación v2 (con ejemplos): {resultado_v2}")