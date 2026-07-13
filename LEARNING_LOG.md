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
## Miércoles - Semana 2

### 🎯 Completado
- ✅ Ejercicio 1: Herencia
- ✅ Validación: 9/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Herencia (clase padre/hijo) | 9/10 ✅ |
| super() | 9/10 ✅ |

### 💻 Archivos creados
- ejercicio_1_herencia.py

### 📊 Commits realizados
1. git commit -m "Ejercicio 1: Herencia - Clases padre e hijo, super()"

### 🧠 Observaciones
- Primer contacto con jerarquías de clases (Agente → ClasificadorProductos, AgenteSoporte, AgenteFraude)
- Buena comprensión de reutilización de código vía herencia

### 💪 Motivación
⭐⭐⭐⭐⭐ (9/10)
Porque: arrancó Semana 2 con base sólida tras cerrar Semana 1 al 100%

---

## Jueves - Semana 2

### 🎯 Completado
- ✅ Ejercicio 2: Polimorfismo
- ✅ Validación: 10/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Polimorfismo | 10/10 ✅ |
| Herencia vs Polimorfismo | 9/10 ✅ |

### 💻 Archivos creados
- ejercicio_2_polimorfismo.py (extendido con NotificadorTelegram)

### 📊 Commits realizados
1. git commit -m "Ejercicio 2: Polimorfismo - Sobrescritura de métodos"

### 🧠 Observaciones
- Extendió el ejercicio agregando NotificadorTelegram sin ayuda, sin tocar código existente — aplicó Open/Closed de forma intuitiva

### 💪 Motivación
⭐⭐⭐⭐⭐ (10/10)
Porque: resolvió sola la extensión del ejercicio (canal nuevo) demostrando pensamiento escalable

---

## Viernes - Semana 2

### 🎯 Completado
- ✅ Ejercicio 3: Encapsulación
- ✅ Validación: 8/10 → 9/10 (tras corrección) ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Encapsulación (público/protegido/privado) | 9/10 ✅ |
| Name mangling | 8/10 ✅ |

### 💻 Archivos creados
- ejercicio_3_encapsulacion.py

### 📊 Commits realizados
1. git commit -m "Ejercicio 3: Encapsulacion - Atributos publicos, protegidos y privados"

### 🧠 Observaciones
- Mezcló inicialmente "punto de control único" con casos de uso al aplicar una regla nueva
- Cerró el concepto con criterio propio: identificó que sin encapsulación cualquier parte del código podría romper la regla de negocio ("sino sería un lío")

### 💪 Motivación
⭐⭐⭐⭐⭐ (9/10)
Porque: llegó por su cuenta a la idea central de encapsulación tras la corrección.

## Sábado - Semana 2 (Cierre)

### 🎯 Completado
- ✅ Proyecto Mini 2: Jerarquía de Agentes
- ✅ AgenteAtencionCliente (reembolso/estafa/urgente + reincidencia 3+)
- ✅ AgenteInventario (stock < 10, alta rotación > 70 ventas/semana - criterio MELI)
- ✅ AgenteVentas (caída ≤ -20%, pico ≥ 40% - criterio MELI)
- ✅ Demostración integrada con los 3 agentes (polimorfismo real)
- ✅ Validación general: 9/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Herencia + Polimorfismo integrados | 9/10 ✅ |
| Contrato de firma uniforme (procesar(self, dato)) | 9/10 ✅ |
| Encapsulación (atributos privados por agente) | 9/10 ✅ |
| Diferencia clase vs instancia | 9/10 ✅ |
| Reflexión auditable (🧠 Pensamiento) | 10/10 ✅ |

### 💻 Archivos creados
- proyecto_mini2_jerarquia_agentes.py (4 clases: AgenteAnalisis + 3 hijos + demo integrada)

### 📊 Commits realizados
1. git commit -m "Proyecto Mini 2: Jerarquia de Agentes - Herencia, Polimorfismo, Encapsulacion y Reflexion Auditable"

### 🧠 Observaciones
- Detectó por su cuenta que la firma de procesar() no coincidía entre padre e hijo, rompiendo el contrato de polimorfismo — corregido con dato como diccionario único
- Aportó umbrales reales de MELI (alta rotación >70, caída de ventas ≥20%, pico ≥40%), mejorando la fidelidad del simulacro
- Confundió inicialmente clase con instancia en un loop; corregido y bien incorporado
- Propuso con criterio propio la estructura de un solo archivo con secciones separadas por prolijidad y visión de portfolio

### 💪 Motivación
⭐⭐⭐⭐⭐ (10/10)
Porque: cerró Semana 2 completa integrando los 3 conceptos con datos reales de la industria y detectando errores de diseño por cuenta propia.
## Martes - Semana 3-4

### 🎯 Completado
- ✅ Product Analyzer (primera versión): limpieza + análisis con datos reales
- ✅ Validación: 9/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Lectura de Excel con Pandas (pd.read_excel) | 9/10 ✅ |
| Limpieza de datos (columnas nulas, encoding, categorías) | 9/10 ✅ |
| Rutas relativas (por qué el script necesita la ruta completa) | 10/10 ✅ |
| value_counts() y apply() en Pandas | 9/10 ✅ |
| Debugging real: venv, terminal PS vs CMD, rutas de archivo | 9/10 ✅ |

### 💻 Archivos creados
- semana-3-4-datos-apis/product_analyzer.py
- semana-3-4-datos-apis/Planilla_Lince_Limpia.xlsx (dato real de negocio)
- ventas_limpio.csv (generado)
- resumen_por_grupo.csv (generado)

### 📊 Commits realizados
1. git commit -m "Product Analyzer: limpieza y analisis de ventas reales con Pandas"

### 🧠 Observaciones
- Trabajó con datos reales de un negocio (no simulados), tomando decisiones de limpieza con criterio profesional: eliminó columnas 100% vacías en vez de rellenar con datos falsos, corrigió categorías solo cuando tenía certeza del dato real
- Resolvió de forma autónoma 3 errores técnicos reales en secuencia: terminal PowerShell vs CMD, módulo no instalado en venv, ruta relativa incorrecta — cada uno diagnosticado y corregido sin frustrarse
- Resultado del análisis: REM-H como categoría líder (43 operaciones), E-COM representa solo 7.6% de las ventas vs 92.4% físico — detectó oportunidad de crecimiento digital
- Ajuste de precisión numérica en la interpretación de negocio (45% no es "mitad y mitad")

### 💪 Motivación
⭐⭐⭐⭐⭐ (10/10)
Porque: pasó de datos simulados a un análisis real de negocio, con debugging genuino de principio a fin — esto ya es material de portfolio real, no solo un ejercicio de clase.
## Martes - Semana 3-4 (continuación)

### 🎯 Completado
- ✅ API Explorer: consumo de API pública real con manejo de errores
- ✅ Validación: 8/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| requests.get() + try/except (Timeout, HTTPError, RequestException) | 9/10 ✅ |
| respuesta.json() → estructura de datos (lista de diccionarios) | 7/10 ✅ |
| Unificación de fuentes de datos en Pandas (Excel, API, dict manual → mismo DataFrame) | 7/10 ✅ |
| Variables de umbral como buena práctica (legibilidad) | 10/10 ✅ |

### 💻 Archivos creados
- semana-3-4-datos-apis/api_explorer.py
- productos_api.csv (generado)

### 📊 Commits realizados
1. git commit -m "API Explorer: consumo de API externa con manejo de errores y analisis Pandas"

### 🧠 Observaciones
- Primera API real consumida de punta a punta, con manejo de errores incluido (no solo camino feliz)
- Pendiente reforzar: la idea de que Excel, API y diccionarios manuales terminan en la misma estructura antes de llegar a Pandas — la fuente cambia, el procesamiento después es igual

### 💪 Motivación
⭐⭐⭐⭐⭐ (9/10)
Porque: cerró un día muy completo — pasó de datos reales de Excel a una API externa real, con debugging autónomo y manejo de errores profesional en ambos casos.

## Miércoles - Semana 5-6

### 🎯 Completado
- ✅ Servidor Flask básico: 4 rutas funcionando
- ✅ Validación: 6/10 → reforzado con corrección ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Flask (servidor que queda escuchando pedidos) | 9/10 ✅ |
| @app.route (decorador, mapea URL → función) | 9/10 ✅ |
| Parámetros en la URL (<nombre>) | 8/10 ✅ |
| Código HTTP 404 devuelto explícitamente | 7/10 ✅ |
| Diferencia entre modificar ruta existente vs. crear ruta nueva | 6/10 ✅ (corregido en el momento) |

### 💻 Archivos creados
- semana-5-6-backend-ml/servidor_basico.py

### 📊 Commits realizados
1. git commit -m "Servidor Flask basico: rutas, parametros de URL y manejo de error 404"

### 🧠 Observaciones
- Primer contacto con un programa que "no termina solo" (servidor persistente) — entendido con claridad
- Confundió inicialmente "agregar ruta nueva" con "modificar ruta existente"; corregido con ejemplo concreto y ejecutado con éxito
- Conectó el código 404 con raise_for_status() de Semana 3-4 por su cuenta

### 💪 Motivación
⭐⭐⭐⭐⭐ (9/10)
Porque: primer servidor Flask funcionando de punta a punta, con manejo de errores y 4 rutas distintas operativas.
## Miércoles - Semana 5-6 (continuación)

### 🎯 Completado
- ✅ SQLite conectado a Flask: base de datos real reemplazando el diccionario simulado
- ✅ Validación: 8/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| SQLite (persistencia real vs. memoria) | 9/10 ✅ |
| CREATE TABLE IF NOT EXISTS | 9/10 ✅ |
| INSERT, SELECT, fetchone(), fetchall() | 8/10 ✅ |
| Lógica de "insertar solo si está vacío" (COUNT) | 7/10 ✅ |
| SQL Injection y por qué usar ? como placeholder | 8/10 ✅ (preguntó en vez de asumir) |

### 💻 Archivos creados
- semana-5-6-backend-ml/servidor_sqlite.py
- semana-5-6-backend-ml/inventario.db (generado)

### 📊 Commits realizados
1. git commit -m "SQLite + Flask: base de datos real conectada al servidor, con proteccion SQL injection"

### 🧠 Observaciones
- Buena práctica: en vez de asumir o inventar qué era SQL Injection, preguntó directamente — se le explicó con ejemplo concreto (DROP TABLE) y quedó bien entendido
- Pequeña confusión en el orden del mecanismo de "no duplicar datos" (CREATE TABLE vs COUNT), corregida en el momento
- Buena decisión técnica: creó un archivo nuevo (servidor_sqlite.py) en vez de sobrescribir el anterior, conservando ambas versiones como referencia

### 💪 Motivación
⭐⭐⭐⭐⭐ (9/10)
Porque: pasó de datos simulados en memoria a una base de datos real persistente en un solo día, entendiendo además un concepto de seguridad real (SQL Injection)

## Jueves - Semana 5-6 (Bloque 1: ML básico)

### 🎯 Completado
- ✅ Clasificador de Alta Rotación con scikit-learn (DecisionTreeClassifier)
- ✅ Validación: 6/10 (con 2 correcciones conceptuales importantes)

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| ML supervisado (features + etiquetas → modelo → predicción) | 7/10 ✅ |
| fit() y predict() | 8/10 ✅ |
| Diferencia entre regla manual y regla aprendida por ML | 7/10 (reforzar) |
| export_text() para visualizar el árbol de decisión | 8/10 ✅ |
| Por qué la regla manual sigue siendo mejor para patrones simples/auditables | 6/10 (reforzar) |

### 💻 Archivos creados
- semana-5-6-backend-ml/clasificador_rotacion_ml.py

### 📊 Commits realizados
1. git commit -m "Clasificador ML: arbol de decision para prediccion de alta rotacion"

### 🧠 Observaciones
- Buena intuición práctica en todas las respuestas, pero faltó profundidad en el "por qué" de fondo: un umbral de ML (17.50) es un artefacto matemático de los datos de entrenamiento, no un criterio de negocio como el umbral manual (10)
- Punto a reforzar: la regla manual no es "provisoria hasta tener más datos para ML" — sigue siendo la mejor opción cuando el patrón es simple y auditable, independientemente de la cantidad de datos
- Comparó correctamente la regla del árbol (stock <= 17.50) con la regla manual de AgenteInventario (stock < 10 AND ventas > 70), detectando que el modelo solo usó 1 de las 2 variables disponibles

### 💪 Motivación
⭐⭐⭐⭐⭐ (8/10)
Porque: primer contacto con ML aplicado a datos propios (simulados a partir del contexto real de Lince), con comparación directa y crítica frente a las reglas manuales ya dominadas
## Viernes - Semana 5-6 (Cierre) — Proyecto Integrador: Recommender API

### 🎯 Completado
- ✅ Ajuste de base de datos (columna ventas_semana + tabla recomendaciones)
- ✅ Modelo ML integrado con datos reales de SQLite
- ✅ Recommender API completo: Flask + SQLite + ML funcionando en conjunto
- ✅ Ruta /recomendar/<nombre> y /historial operativas
- ✅ Validación general: 7.5/10 ✅

### 📚 Conceptos aprendidos
| Concepto | Comprensión |
|----------|-------------|
| Arquitectura integrada (Flask + SQLite + ML) | 9/10 ✅ |
| Entrenar el modelo una sola vez al arrancar (no en cada pedido) | 10/10 ✅ |
| ALTER TABLE / UPDATE en SQLite | 8/10 ✅ |
| Los 4 lugares a tocar al agregar una variable nueva al modelo | 8/10 ✅ (con guía) |
| Diferencia entre "aprendizaje" (ML) y "memoria" (agentes conversacionales) | 8/10 ✅ |
| Rol del analista: auditar el modelo contra la regla de negocio real | 7/10 ✅ |

### 💻 Archivos creados
- semana-5-6-backend-ml/ajustar_db.py
- semana-5-6-backend-ml/recommender_api.py

### 📊 Commits realizados
1. git commit -m "Recommender API: integracion de Flask, SQLite y ML para prediccion de rotacion"

### 🧠 Observaciones
- Detectó por cuenta propia el caso real de "teclado" (stock bajo, ventas bajas) donde el modelo predijo distinto a lo que diría la regla manual completa — conectó esto directamente con la limitación de "pocos datos de entrenamiento" vista el jueves
- Buena práctica descubierta: antes de agregar una columna nueva a la base, revisar si ya existe (el caso de "precio", que ya estaba desde el Miércoles)
- Distinguió con ayuda la diferencia entre "aprendizaje" de un modelo ML y "memoria" de un agente conversacional — dos conceptos que sonaban parecidos pero son de dominios distintos
- Mostró interés genuino en mejorar la forma de formular preguntas técnicas — buena señal de autoconciencia sobre su propio proceso de aprendizaje

### 💪 Motivación
⭐⭐⭐⭐⭐ (10/10)
Porque: cerró el proyecto más grande del programa hasta ahora, integrando 3 tecnologías distintas en un sistema funcional de punta a punta, con capacidad de auditar críticamente las limitaciones del propio modelo que construyó