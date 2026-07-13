# EJERCICIO: APIs EXTERNAS REALES
# Tema: Consumir una API pública, manejar errores, analizar con Pandas

import requests
import pandas as pd

# ════════════════════════════════════════
# PARTE 1: Consultar la API con manejo de errores
# ════════════════════════════════════════

def obtener_productos(url):
    print("🧠 Pensamiento [API Explorer]:")
    print(f"   - Consultando: {url}")

    try:
        respuesta = requests.get(url, timeout=5)
        respuesta.raise_for_status()
        print(f"   - Código de respuesta: {respuesta.status_code} (OK)")
        return respuesta.json()
    except requests.exceptions.Timeout:
        print("   → Conclusión: FALLO, la API tardó demasiado en responder")
        return None
    except requests.exceptions.HTTPError as error:
        print(f"   → Conclusión: FALLO, error HTTP ({error})")
        return None
    except requests.exceptions.RequestException as error:
        print(f"   → Conclusión: FALLO, error de conexión ({error})")
        return None


# ════════════════════════════════════════
# PARTE 2: Traer los datos y convertir a DataFrame
# ════════════════════════════════════════

datos = obtener_productos("https://fakestoreapi.com/products")

if datos is not None:
    df = pd.DataFrame(datos)
    print(f"\n🧠 Pensamiento [Procesamiento]:")
    print(f"   - Productos recibidos: {len(df)}")
    print(f"   - Columnas disponibles: {list(df.columns)}")

    # ════════════════════════════════════════
    # PARTE 3: Análisis simple — productos caros vs baratos
    # ════════════════════════════════════════

    UMBRAL_PRECIO_ALTO = 100

    df["categoria_precio"] = df["price"].apply(
        lambda x: "ALTO" if x > UMBRAL_PRECIO_ALTO else "NORMAL"
    )

    resumen = df["categoria_precio"].value_counts()

    print(f"\n🧠 Pensamiento [Análisis de precios]:")
    print(f"   - Umbral definido: > ${UMBRAL_PRECIO_ALTO}")
    print(f"   - Productos ALTO: {resumen.get('ALTO', 0)} | Productos NORMAL: {resumen.get('NORMAL', 0)}")
    print(f"   → Conclusión: {resumen.get('ALTO', 0)} de {len(df)} productos están por encima del umbral")

    # ════════════════════════════════════════
    # PARTE 4: Guardar resultado
    # ════════════════════════════════════════

    df.to_csv("productos_api.csv", index=False)
    print("\n✅ Archivo guardado: productos_api.csv")
else:
    print("\n⚠️ No se pudo completar el análisis por falla en la API")