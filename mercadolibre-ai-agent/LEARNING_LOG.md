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

## Domingo 28 de Junio - TURNO COMPLETO ✅ 100% COMPLETADO

### 🎯 Tareas del Día
- **Turno Mañana (2h):** Ejercicios 3-4, Resolución de venv, Introducción a REGEX
- **Turno Tarde (4h):** Proyecto Mini 1 - Agente Clasificador Profesional

### ✅ TURNO MAÑANA - LOGROS

**Problema de venv RESUELTO:**
- ❌ venv estaba fuera de mercadolibre-ai-agent/
- ✅ Solución: `..\venv\Scripts\activate` (subir carpeta)
- ✅ Workflow definitivo establecido

**Ejercicio 3: Clasificador Reactivo**
- Archivo: `ejercicio_3_clasificador.py`
- Concepto: Busca palabras clave → Clasifica
- BUG encontrado: "lg" dentro de "algodón" → falso positivo
- Solución: REGEX (palabras exactas, no substrings)

**Ejercicio 4: Clasificador Inteligente (Deliberativo)**
- Archivo: `ejercicio_4_clasificador_inteligente.py`
- Nuevos conceptos: **OOP (Clases, métodos, atributos)**
- Aprendizaje: Accuracy 80% → 83.3%
- Memoria: `self.patrones_aprendidos`, `self.historial`

**REGEX Implementado:**
```python
import re
patron = r'\b' + palabra + r'\b'
if re.search(patron, texto.lower()):
    # Encontró palabra completa (no substring)
```

### ✅ TURNO TARDE - PROYECTO MINI 1

**Archivo:** `proyecto_mini_1_clasificador_profesional.py`

**Componentes:**

1. **Clase `ClasificadorProfesional`**
   - Constructor (`__init__`): Inicializa memoria, datos, categorías
   - `_buscar_con_regex()`: Busca palabras exactas
   - `clasificar()`: Clasifica con inteligencia (memoria + palabras clave)
   - `procesar_producto()`: Procesa completo (clasifica + registra + aprende)
   - `calcular_metricas()`: Calcula accuracy
   - `reporte_detallado()`: Genera reporte profesional

2. **Atributos (Memoria del agente)**
   - `self.nombre`: Identificación del agente
   - `self.fecha_creacion`: Timestamp
   - `self.historial`: Lista de todas las clasificaciones
   - `self.patrones_aprendidos`: Diccionario de palabras aprendidas
   - `self.errores`: Lista de errores cometidos
   - `self.categorias`: Palabras clave por categoría

3. **Flujo Mental del Agente**
Ver producto

↓

¿Aprendí algo parecido? (memoria)

↓ SÍ → Usar memoria

↓ NO → Buscar en palabras clave (con REGEX)

↓

Clasificar

↓

¿Me equivoqué? (comparar con real)

↓ SÍ → APRENDER este patrón

↓ NO → Continuar sin aprender

↓

Registrar en historial
4. **Ejecución (2 fases)**
   - **FASE 1:** Entrenar con 5 productos conocidos
   - **FASE 2:** Probar con 2 productos nuevos
   - **RESULTADO:** Agente mejora y demuestra aprendizaje

### 📚 Conceptos Clave Aprendidos (Domingo)

| Concepto | Definición | Aplicación |
|----------|-----------|-----------|
| **OOP (Programación Orientada a Objetos)** | Organizar código en clases con estado y comportamiento | ClasificadorProfesional |
| **Clase** | Molde para crear objetos | class ClasificadorProfesional |
| **Constructor (__init__)** | Método que corre al crear un objeto | Inicializa memoria |
| **self** | Referencia al objeto mismo | self.historial, self.nombre |
| **Atributos** | Propiedades del objeto | self.*, guardan datos |
| **Métodos** | Funciones dentro de la clase | clasificar(), aprender() |
| **REGEX** | Expresiones regulares para búsqueda precisa | r'\bpalabra\b' |
| **\b (límite de palabra)** | Patrón REGEX para palabra completa | Evita "lg" en "algodón" |
| **Agente Deliberativo** | Toma decisiones informadas usando memoria | Mejora con experiencia |
| **Aprendizaje por error** | Guarda patrones cuando se equivoca | Accuracy: 80% → 83% |

### 🧠 Comprensión Demostrada

**Preguntas de validación (respondidas sin mirar docs):**

1. ¿Quién es `__init__`?
   - ✅ Constructor que inicializa memoria, datos, diccionario

2. ¿Qué es `self.historial`?
   - ✅ Lista vacía que se llena con cada producto procesado

3. ¿Cómo aprende el agente?
   - ✅ Mediante experiencia; si se equivoca, aprende y guarda en memoria

4. ¿Por qué REGEX?
   - ✅ Permite buscar palabras exactas y aisladas (no substrings)

5. ¿Flujo completo?
   - ✅ Ver → buscar memoria → buscar palabras clave → clasificar → si error aprender → registrar

**Puntuación: 48/50 (96% de comprensión)** ✅

### 📊 Commits del Día (Domingo)

1. `git commit -m "Semana 1: Ejercicios 3-4 (Clasificador Reactivo e Inteligente)"`
2. `git commit -m "LEARNING_LOG: Domingo mañana completado - Ejercicios 3-4 + OOP"`
3. `git commit -m "Proyecto Mini 1: Clasificador Profesional con OOP, REGEX, Memoria y Aprendizaje"`

**Total commits Domingo: 3**
**Total líneas de código: ~600 líneas**

### 💪 Motivación Domingo

⭐⭐⭐⭐⭐ (10/10)

**Por qué:** 
- Pasé de "entiendo conceptos" a "construyo sistemas que aprenden"
- Código profesional, no ejercicios de libro
- Entendí OOP de verdad (no solo memoricé)
- Resolví bugs reales (venv, REGEX)
- Portfolio profesional completado para Semana 1

### 🎯 Resumen Semana 1 Completa

**Viernes:**
- ✅ Setup profesional
- ✅ Git + venv + estructura

**Sábado:**
- ✅ Teoría PEAS
- ✅ Ejercicios 1-2 (Python básico)
- ✅ Conceptos de agentes

**Domingo:**
- ✅ Ejercicios 3-4 (Clasificadores)
- ✅ OOP + REGEX
- ✅ Proyecto Mini 1 (profesional)
- ✅ Comprensión validada

### 📊 Estadísticas Semana 1

- **Archivos creados:** 7 Python + 4 Markdown = 11 total
- **Líneas de código:** ~800 líneas
- **Commits:** 6 commits documentados
- **Conceptos aprendidos:** 20+ conceptos clave
- **Ejercicios completados:** 4 ejercicios + 1 proyecto
- **Bugs resueltos:** 3 (venv, substring, estructura)
- **Herramientas dominadas:** Git, Python, OOP, REGEX, Markdown

### 🚀 Próxima Semana (Semana 2)

**Tema:** Agentes Básicos + OOP Avanzado
- Terminología oficial (Percepción, Decisión, Acción)
- Herencia en clases
- Polimorfismo
- Proyecto Mini 2: Agente más complejo

### 💡 Lecciones Aprendidas

1. **Copiar y pegar ≠ Aprendizaje** → Necesito ENTENDER cada línea
2. **Debug es aliado** → "lg" en "algodón" me enseñó REGEX
3. **OOP es poder** → El agente tiene memoria, aprende, mejora
4. **Portfolio > Teoría** → Código real > ejercicios de libro
5. **Git es profesionalismo** → Cada commit cuenta la historia

### ✨ Conclusión

**Semana 1 = Transformación completa**

De "¿Qué es un agente?" a "Construí un agente que aprende y mejora"

El código está listo para portfolio. La comprensión es real.

**Próximo objetivo:** Escalar a problemas más complejos (Semana 2+)

---