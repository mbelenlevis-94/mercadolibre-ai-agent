# 📔 Learning Log - Diario de Aprendizaje

## Semana 1: Python Fundamentals + Agentes Básicos

---

## Viernes 26 de Junio - Setup Day ✅ COMPLETADO

### 🎯 Tarea del Día
Configurar entorno de trabajo profesional: Git, Python venv, estructura de carpetas, archivos de configuración.

### ✅ Logros Completados

**Herramientas Instaladas:**
- ✅ Git (rastreador de cambios)
- ✅ Python 3.14.5
- ✅ Virtual Environment (venv) creado y activado

**Estructura Creada:**
- ✅ 8 carpetas (semana-1 a semana-10, docs)
- ✅ 3 archivos configuración (README.md, LEARNING_LOG.md, requirements.txt)
- ✅ Primer commit a Git: "Setup inicial: estructura y archivos configuración"

**Configuración Git:**
- Usuario: Maria Belen Levis
- Email: m.belenlevis@gmail.com

### 📚 Conceptos Clave Aprendidos

| Concepto | Definición | Por qué Importa |
|----------|-----------|-----------------|
| **mkdir** (make directory) | Crear carpetas en terminal | Alternativa profesional a clicks |
| **Git** (rastreador cambios) | Guardar historial de código | Industria estándar; MercadoLibre lo usa |
| **venv** (virtual environment) | Burbuja Python aislada del sistema | Cada proyecto independiente; sin conflictos |
| **Estructura profesional** | Carpetas por semana + docs | Aprendizaje visible; ordenado; escalable |
| **PEAS** | Performance, Environment, Actuators, Sensors | Marco para analizar cualquier agente |
| **Agentes Reactivos** | Sin memoria, responden rápido a estímulos | Simples pero limitados |

### 🧠 Dudas Resueltas
- ¿`mkdir` qué es? → Crear carpetas en terminal (comando = hacer directorio)
- ¿Por qué estructura? → Profesionalismo, orden, visible en GitHub para MercadoLibre
- PowerShell vs CMD → CMD permite ejecutar scripts sin restricciones de seguridad
- ¿Git config global? → Se guarda de una vez para todos los proyectos futuros

### 📊 Recursos Utilizados
- Guía Setup Completa (explicación conceptual de cada herramienta)
- Guía Estructura Proyecto (por qué esta organización)
- PDF Fundamentos Agentes IA Fase 1 (teoría)

### 💪 Motivación Hoy
⭐⭐⭐⭐⭐ (9/10)

**Por qué:** Setup 100% completado sin errores críticos. Ambiente profesional listo. Conceptos claros. Mentalidad correcta (entender, no solo hacer). Listo para código real mañana.

### 🎯 Próximas Metas
- [ ] **Sábado:** Lectura PDF Secciones 1-3 (PEAS, Agentes Reactivos)
- [ ] **Sábado:** Ejercicios Python (variables, loops, control de flujo)
- [ ] **Domingo:** Proyecto Mini 1 - Termostato Reactivo
- [ ] **Fin de semana:** Primer commit con código funcional

---

## Sábado (próximo)

*A completar después*

---

## Resumen Conceptual - Semana 1

### ¿Qué es un Agente?
Entidad que:
- **Percibe** el entorno (sensores)
- **Decide** qué hacer (reasoning)
- **Actúa** (actuadores)
- Busca **maximizar desempeño** (performance)

### Tipos de Agentes (Semana 1)
- **Reactivo:** Ve → Actúa (rápido, sin memoria)
- **Deliberativo:** Ve → Piensa → Actúa (lento, con memoria)

### Mi Setup
mercadolibre-ai-agent/

├── .git/                          (Git guarda aquí)

├── venv/                          (Python aislado)

├── semana-1-python-basics/        (Primer aprendizaje)

├── semana-2-agentes-basicos/

├── ... (semanas 3-10)

├── docs/                          (Documentación)

├── README.md                      (Explicación general)

├── LEARNING_LOG.md                (Este archivo)

└── requirements.txt               (Dependencias Python)
---
## Sábado 27 de Junio - DÍA 1 DE CÓDIGO ✅ COMPLETADO

### 🎯 Tarea del Día
Leer fundamentos de Agentes IA y crear primeros ejercicios Python ejecutables.

### ✅ Logros Completados

**Teoría (PDF - Secciones 1-3):**
- ✅ Leí: "Introducción a los Agentes de IA"
- ✅ Leí: "Arquitectura PEAS"
- ✅ Leí: "Agentes Reactivos vs Deliberativos"
- ✅ Tomé notas en `notas_lectura.md`

**Código Python (Sábado):**
- ✅ **Ejercicio 1:** Variables y tipos de datos
  - Archivo: `ejercicio_1_variables.py`
  - Tema: Agente Termostato (PEAS)
  - Resultado: Programa ejecutable, lee temperatura y decide acción
  
- ✅ **Ejercicio 2:** Loops - Agente Reactivo
  - Archivo: `ejercicio_2_loops.py`
  - Tema: Simulación de 10 ciclos (percepción-decisión-acción)
  - Resultado: Agente funciona 10 veces con temperaturas aleatorias

### 📚 Conceptos Clave Aprendidos (Sábado)

| Concepto | Definición | Aplicación |
|----------|-----------|-----------|
| **PEAS** | Performance, Environment, Actuators, Sensors | Marco para analizar agentes |
| **Agente Reactivo** | Sin memoria, responde rápido a estímulos | Termostato, sensor automático |
| **Variables** | Contenedores de datos (números, texto) | Guardar temperatura, estado |
| **Condicionales (if/elif/else)** | Lógica de decisión del agente | Si temperatura < 18 → Calefacción |
| **Loops (for)** | Repetir acciones múltiples veces | Simular 10 ciclos del agente |
| **Diccionarios** | Guardar múltiples datos juntos | Resultado: {"temp": 22.5, "estado": "CÓMODO"} |
| **f-strings** | Imprimir variables en texto | `f"Temperatura: {temperatura}°C"` |
| **random.uniform()** | Generar números aleatorios | Simular lecturas de sensor variables |

### 🧠 Dudas Resueltas (Sábado)

| Duda | Respuesta |
|------|----------|
| ¿PowerShell vs CMD? | CMD es más fácil para venv en Windows |
| ¿Dónde guardar archivos? | En carpeta correcta: `semana-1-python-basics/` |
| ¿Qué es un loop? | Repetir código N veces sin escribirlo N veces |
| ¿Cómo agente percibe? | Variables como sensores (temperatura_actual) |
| ¿Cómo agente decide? | Condicionales (if/elif/else) |
| ¿Cómo agente actúa? | Print, variables, diccionarios guardan resultado |

### 📊 Código Ejecutado (Comprobado ✅)

**Ejercicio 1:**
Temperatura actual: 22.5°C

Rango cómodo: 18°C a 25°C

Estado: ✅ CÓMODO

Acción: SISTEMA INACTIVO

es_confortable: True

**Ejercicio 2 (10 ciclos - ejemplo):**
[Ciclo  1] 🔥 Temp: 16.3°C → CALEFACCIÓN ON

[Ciclo  2] ✅ Temp: 21.8°C → INACTIVO

[Ciclo  3] ❄️ Temp: 26.5°C → AIRE ACONDICIONADO ON

... (7 ciclos más)

### 📚 Recursos Utilizados
- PDF: Fundamentos_Agentes_IA_Fase1.pdf (Secciones 1-3)
- Editor: VS Code
- Lenguaje: Python 3.14.5
- Control de versiones: Git

### 📝 Commits Realizados (Sábado)
1. `git commit -m "Semana 1: Ejercicios Python 1-2 (variables, loops)"`
   - Agregó: 2 archivos Python + notas de lectura
   - Líneas: 233 insertadas

### 💪 Motivación: ⭐⭐⭐⭐⭐ (10/10)

**Por qué:** Pasé de "entender teoría" a "código ejecutándose". Vi mi primer agente funcionando en pantalla. Python no es mágico, es lógica. Confianza: 📈📈

### 🎯 Próximas Metas
- [ ] **Domingo (mañana):** Ejercicios 3-4 (PEAS, clasificación agentes)
- [ ] **Domingo:** Proyecto Mini 1 - Termostato Deliberativo (agente con memoria)
- [ ] **Fin de semana:** Tercer commit a Git
- [ ] **Próxima semana:** Semana 2 - Agentes básicos + OOP

---

## Resumen Conceptual - Semana 1

### Agente = Percibe + Decide + Actúa
SENSORES (Input) → LÓGICA (Decisión) → ACTUADORES (Output)

temperatura_actual  → if/elif/else    → print(acción)

random.uniform()    → Condicionales   → Variables, diccionarios

### Mi Primer Agente (Termostato)

```python
# PERCEPCIÓN
temperatura = 22.5

# DECISIÓN
if temperatura < 18:
    accion = "CALEFACCIÓN"
elif temperatura > 25:
    accion = "A/C"
else:
    accion = "INACTIVO"

# ACCIÓN
print(accion)
```

### Diferencia Reactivo vs Deliberativo

- **Reactivo:** Ve → Actúa (rápido, sin memoria)
- **Deliberativo:** Ve → Piensa → Actúa (lento, con memoria, próximo)

---

**Estado Actual:** 2 ejercicios completados, 2 commits realizados, confianza en aumento.

**Siguiente:** Domingo = Proyecto Mini 1 (Agente Deliberativo) ✨
## Domingo 28 de Junio - TURNO MAÑANA ✅ COMPLETADO

### 🎯 Tarea del Turno
Ejercicios 3-4: Clasificador de Productos (Reactivo e Inteligente). Resolución de problema de venv.

### ✅ Logros Completados

**Problema Resuelto:**
- ❌ venv estaba fuera de mercadolibre-ai-agent/
- ✅ Solución: Usar `..` para subir carpeta
- ✅ Comando permanente: `..\venv\Scripts\activate`

**Código Ejecutado:**
- ✅ **Ejercicio 3:** Clasificador Reactivo
  - Archivo: `ejercicio_3_clasificador.py`
  - Procesa: 5 productos, los clasifica en categorías
  - Resultado: ELECTRÓNICA (3), ROPA (2)
  
- ✅ **Ejercicio 4:** Clasificador Inteligente (Deliberativo)
  - Archivo: `ejercicio_4_clasificador_inteligente.py`
  - Nuevos conceptos: Clases (OOP), métodos, atributos
  - APRENDE de errores: accuracy 80% → 83.3%
  - Mantiene memoria: `self.patrones`, `self.historial`

### 📚 Conceptos Clave (Turno Mañana)

| Concepto | Definición | Aplicación |
|----------|-----------|-----------|
| **OOP (Programación Orientada a Objetos)** | Organizar código en clases y objetos | ClasificadorInteligente |
| **Clases** | Plantilla para crear objetos | `class ClasificadorInteligente:` |
| **Métodos** | Funciones dentro de una clase | `def clasificar()`, `def aprender()` |
| **Atributos** | Propiedades del objeto | `self.historial`, `self.patrones` |
| **Constructor (__init__)** | Inicializa el objeto | `def __init__(self):` |
| **Self** | Referencia al objeto mismo | `self.historial = []` |
| **Memoria** | Guardar información entre ciclos | Agente deliberativo |
| **Aprendizaje** | Mejorar con experiencia | Accuracy: 80% → 83% |

### 📊 Comparación: Ejercicio 3 vs 4

| Aspecto | Ejercicio 3 (Reactivo) | Ejercicio 4 (Deliberativo) |
|--------|----------------------|--------------------------|
| Memoria | ❌ No | ✅ Sí |
| Aprende | ❌ No | ✅ Sí |
| Mejora | ❌ No | ✅ Sí (80% → 83%) |
| Complejidad | Baja | Media (OOP) |
| Real para MELI | ✅ Parcialmente | ✅ Completamente |

### 💪 Motivación: ⭐⭐⭐⭐⭐ (10/10)

**Por qué:** Pasé de variables simples (Ejercicio 1) a CLASES QUE APRENDEN (Ejercicio 4). Entendí por primera vez cómo un agente de verdad mejora. El clasificador inteligente es REAL: MercadoLibre lo hace diariamente.

### 🎯 Próximo: TURNO TARDE
- Proyecto Mini 1: Agente Clasificador profesional
- Interfaz mejorada + análisis de errores
- Commit final del día

---