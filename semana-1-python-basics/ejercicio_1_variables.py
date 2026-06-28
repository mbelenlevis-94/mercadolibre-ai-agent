# EJERCICIO 1: Variables y Tipos de Datos
# Tema: Agente Termostato (concepto PEAS)

# === SENSORES: Leer temperatura ===
temperatura_actual = 22.5      # Sensor lee temperatura
temperatura_minima = 18        # Límite inferior cómodo
temperatura_maxima = 25        # Límite superior cómodo

# === MOSTRAR VALORES ===
print("=" * 50)
print("AGENTE TERMOSTATO - LECTURA DE SENSORES")
print("=" * 50)
print(f"Temperatura actual: {temperatura_actual}°C")
print(f"Rango cómodo: {temperatura_minima}°C a {temperatura_maxima}°C")
print()

# === LÓGICA DE DECISIÓN (Agente Reactivo) ===
# Si temperatura < mínima → CALEFACCIÓN
# Si temperatura > máxima → AIRE ACONDICIONADO
# Si está en rango → INACTIVO

if temperatura_actual < temperatura_minima:
    accion = "ENCENDER CALEFACCIÓN"
    estado = "🔥 FRÍO"
elif temperatura_actual > temperatura_maxima:
    accion = "ENCENDER AIRE ACONDICIONADO"
    estado = "❄️ CALOR"
else:
    accion = "SISTEMA INACTIVO"
    estado = "✅ CÓMODO"

# === ACTUADORES: Ejecutar acción ===
print(f"Estado: {estado}")
print(f"Acción: {accion}")
print()

# === GUARDAR RESULTADO EN VARIABLE ===
resultado = {
    "temperatura": temperatura_actual,
    "rango_min": temperatura_minima,
    "rango_max": temperatura_maxima,
    "estado": estado,
    "accion": accion,
    "es_confortable": temperatura_minima <= temperatura_actual <= temperatura_maxima
}

print("Resultado final del agente:")
print(resultado)
print("=" * 50)