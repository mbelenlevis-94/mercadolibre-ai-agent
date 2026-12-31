# 🤖 Mercado Libre AI Agent — Agente de Atención al Cliente con IA

Programa intensivo autodidacta de 10 semanas: desde Python básico hasta un Agente de IA funcional con Claude API, aplicado a un caso real de e-commerce.

---

## 📋 Descripción

Este repositorio documenta el recorrido completo de aprendizaje y el proyecto final: un **agente conversacional de atención al cliente** construido con la API de Claude (Anthropic), capaz de:

- Consultar stock y precios en tiempo real desde una base de datos SQLite
- Calcular descuentos aplicando reglas de negocio (tipo de cliente, tope máximo en pesos)
- Detectar reclamos críticos por palabras clave y reincidencia del cliente
- Decidir por sí mismo qué herramientas usar y en qué orden, según la consulta recibida
- Registrar un historial auditable de cada decisión tomada (logging persistente)
- Responder vía API REST (Flask), lista para integrarse con cualquier cliente

El proyecto está construido sobre datos y procesos reales de e-commerce (Mercado Libre, Tienda Nube), inspirados en la operación diaria de Torque Surf Shop.

---

## 🛠️ Stack Tecnológico

| Categoría | Herramientas |
|---|---|
| Lenguaje | Python |
| IA / Agentes | Claude API (Anthropic) — Tool Use / Function Calling |
| Backend | Flask |
| Base de datos | SQLite |
| Datos | Pandas, openpyxl |
| Machine Learning | scikit-learn (DecisionTreeClassifier) |
| Otros | python-dotenv, requests |

---

## 🏗️ Arquitectura del Agente Final

```
Cliente (HTTP POST) escribe una consulta
              │
              ▼
      Flask → /consultar
              │
              ▼
     Agente (Claude API + Tools)
              │
      ¿necesita más datos?
        ┌─────┴─────┐
       Sí            No
        │             │
        ▼             ▼
   Ejecuta Tool    Responde directo
        │
        ▼
  SQLite (productos, reclamos)
        │
        ▼
  Resultado → vuelve a Claude
        │
        ▼
  Se repite hasta stop_reason = "end_turn"
        │
        ▼
  Respuesta final + log guardado (agente_logs)
```

**Tools disponibles:**
- `consultar_stock(nombre_producto)` — stock y precio de un producto
- `calcular_descuento(tipo_cliente, producto, precio)` — descuento según cliente, con tope máximo de $3.000
- `consultar_historial_reclamos(cliente_id, reclamo_nuevo)` — detecta reclamos críticos (palabras clave o reincidencia ≥3)

---

## 🚀 Cómo ejecutarlo

```bash
# 1. Clonar el repositorio
git clone https://github.com/mbelenlevis-94/mercadolibre-ai-agent.git
cd mercadolibre-ai-agent

# 2. Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear archivo .env con tu API key de Anthropic
echo ANTHROPIC_API_KEY=sk-ant-tu-key-aqui > .env

# 5. Inicializar la base de datos del agente
python semana-8-9-agentes/inicializar_agente_db.py

# 6. Levantar el servidor del agente
python semana-8-9-agentes/agente_atencion_cliente.py
```

**Probar el agente** (con el servidor corriendo, desde otra terminal):
```bash
curl -X POST http://127.0.0.1:5000/consultar \
  -H "Content-Type: application/json" \
  -d "{\"mensaje\": \"Tenes stock de mouse?\"}"
```

---

## 📸 Demo

Ejemplo real: consulta de stock + cálculo de descuento VIP con tope máximo aplicado — el agente resuelve la tarea en 3 pasos, decidiendo por sí mismo qué herramientas necesita:

![Demo del agente](docs/screenshots/caso_teclado_descuento_vip.png)

---

## 📚 Recorrido de aprendizaje — 10 semanas

| Semana | Tema | Estado |
|---|---|---|
| 1 | Python fundamentals + agentes básicos (PEAS, OOP inicial) | ✅ Completa |
| 2 | OOP avanzado: Herencia, Polimorfismo, Encapsulación, Abstracción | ✅ Completa |
| 3-4 | Datos + APIs: Pandas, limpieza de datos reales, requests | ✅ Completa |
| 5-6 | Backend + ML: Flask, SQLite, scikit-learn | ✅ Completa |
| 7 | Claude API + Prompting: roles, few-shot, iteración | ✅ Completa |
| 8-9 | Agentes IA profesionales: Tools, Function Calling, Logging | ✅ Completa |
| 10 | Capstone: Polish, Portfolio, Postulación | ✅ Completa |

Ver [`LEARNING_LOG.md`](./LEARNING_LOG.md) para el detalle día por día, incluyendo errores reales encontrados y cómo se resolvieron.

---

## 📁 Estructura del repositorio

```
mercadolibre-ai-agent/
├── semana-1-python-basics/       → Fundamentos de Python, primer clasificador
├── semana-2-agentes-basicos/     → OOP: Herencia, Polimorfismo, Encapsulación
├── semana-3-4-datos-apis/        → Pandas, limpieza de datos reales, APIs externas
├── semana-5-6-backend-ml/        → Flask, SQLite, Machine Learning, Recommender API
├── semana-7-claude-api/          → Primeros pasos con Claude API y prompting
├── semana-8-9-agentes/           → Agente final: Tools, logging, Flask (proyecto capstone)
├── semana-10-capstone/           → Documentación y cierre del portfolio
├── LEARNING_LOG.md               → Diario de aprendizaje semana a semana
├── requirements.txt              → Dependencias del proyecto
└── README.md                     → Este archivo
```

---

## 💡 Aprendizajes destacados

- **Diseño de Tools determina el comportamiento del agente:** si dos herramientas no dependen entre sí, Claude las ejecuta en paralelo; si una necesita el resultado de la otra, las ejecuta en cadena — el número de "vueltas" del agente no es fijo, se adapta según las dependencias reales entre las funciones.
- **Auditoría crítica de sistemas propios:** durante el desarrollo se detectaron y corrigieron bugs reales (un modelo de ML con datos de entrenamiento insuficientes, una regla de descuento con validación silenciosa incorrecta), aplicando siempre verificación empírica antes de confiar en un resultado.
- **Manejo de errores como parte del diseño, no como añadido:** cada Tool devuelve mensajes de error como texto (`"ERROR: ..."`) en vez de interrumpir el programa, permitiendo que el agente siga la conversación con normalidad incluso ante datos inválidos.

---

## 👤 Autora

**María Belén Levis** — Profesional en gestión operativa y e-commerce (Mercado Libre, Tienda Nube), en transición hacia roles de Análisis de Datos y Gestión en el ecosistema tecnológico.

Desarrollado de forma autodidacta, con asistencia de Claude (Anthropic) para la
implementación.

📧 m.belenlevis@gmail.com
