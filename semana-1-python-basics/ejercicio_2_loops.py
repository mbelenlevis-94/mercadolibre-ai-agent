# EJERCICIO 2: Loops - Agente Reactivo en Acción
# Tema: Simulación de 10 ciclos de percepción-decisión-acción

import random

print("=" * 70)
print("AGENTE TERMOSTATO REACTIVO - SIMULACIÓN DE 10 CICLOS")
print("=" * 70)
print()

# Parámetros del agente
temp_min = 18
temp_max = 25

# Simulamos 10 ciclos
for ciclo in range(1, 11):
    
    # === CICLO 1: PERCEPCIÓN (Sensor lee temperatura) ===
    temperatura = round(random.uniform(15, 30), 1)
    
    # === CICLO 2: DECISIÓN (Lógica del agente) ===
    if temperatura < temp_min:
        accion = "CALEFACCIÓN ON"
        emoji = "🔥"
    elif temperatura > temp_max:
        accion = "AIRE ACONDICIONADO ON"
        emoji = "❄️"
    else:
        accion = "INACTIVO"
        emoji = "✅"
    
    # === CICLO 3: ACCIÓN + REPORTE ===
    print(f"[Ciclo {ciclo:2d}] {emoji} Temp: {temperatura:5.1f}°C → {accion}")

print()
print("=" * 70)
print("✓ Simulación completada: 10 ciclos de agente reactivo")
print("=" * 70)