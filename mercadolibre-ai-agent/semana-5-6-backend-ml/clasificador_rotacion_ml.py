# EJERCICIO 3: MACHINE LEARNING BÁSICO
# Tema: Clasificador de Alta Rotación con scikit-learn

# ════════════════════════════════════════
# PARTE 1: Preparar los datos de entrenamiento
# ════════════════════════════════════════

from sklearn.tree import DecisionTreeClassifier
import pandas as pd

# Datos históricos simulados: [stock, ventas_semana] → etiqueta conocida
# (en un caso real, esto vendría de meses de histórico de tu Excel)
datos_entrenamiento = [
    [50, 20],   # stock alto, pocas ventas
    [45, 15],
    [60, 30],
    [8, 95],    # stock bajo, muchas ventas
    [5, 120],
    [10, 80],
    [30, 40],
    [25, 35],
    [6, 150],
    [55, 10],
]

etiquetas_conocidas = [
    "NORMAL", "NORMAL", "NORMAL",
    "ALTA_ROTACION", "ALTA_ROTACION", "ALTA_ROTACION",
    "NORMAL", "NORMAL",
    "ALTA_ROTACION", "NORMAL"
]

print("🧠 Pensamiento [Entrenamiento del modelo]:")
print(f"   - Ejemplos de entrenamiento: {len(datos_entrenamiento)}")
print(f"   - Distribución de etiquetas: {etiquetas_conocidas.count('ALTA_ROTACION')} ALTA_ROTACION, {etiquetas_conocidas.count('NORMAL')} NORMAL")

# ════════════════════════════════════════
# PARTE 2: Entrenar el modelo
# ════════════════════════════════════════

modelo = DecisionTreeClassifier(random_state=42)
modelo.fit(datos_entrenamiento, etiquetas_conocidas)

print("   → Conclusión: modelo entrenado con éxito")

# ════════════════════════════════════════
# PARTE 3: Predecir con casos nuevos (del mundo real)
# ════════════════════════════════════════

casos_nuevos = [
    [7, 100],   # parece alta rotación
    [40, 25],   # parece normal
    [12, 75],   # caso ambiguo, a ver qué dice el modelo
]

predicciones = modelo.predict(casos_nuevos)

print(f"\n🧠 Pensamiento [Predicción]:")
for caso, prediccion in zip(casos_nuevos, predicciones):
    stock, ventas = caso
    print(f"   - Producto con stock={stock}, ventas_semana={ventas} → Predicción: {prediccion}")
    # ════════════════════════════════════════
# PARTE 4: Visualizar la regla que aprendió el modelo
# ════════════════════════════════════════

from sklearn.tree import export_text

reglas = export_text(modelo, feature_names=["stock", "ventas_semana"])
print(f"\n🧠 Pensamiento [Regla descubierta por el modelo]:")
print(reglas)