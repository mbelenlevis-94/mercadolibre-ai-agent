# EJERCICIO 1: HERENCIA
# Tema: Clase padre + clases hijo heredan

# ════════════════════════════════════════════════════════════
# PARTE 1: CLASE PADRE (general)
# ════════════════════════════════════════════════════════════

class Agente:
    """Clase PADRE - Define comportamiento general de cualquier agente"""
    
    def __init__(self, nombre, version="1.0"):
        """Constructor del padre"""
        self.nombre = nombre
        self.version = version
        self.creado = "2024-06-28"
        print(f"✓ Agente '{self.nombre}' creado (v{self.version})")
    
    def procesar(self):
        """Método general - será sobrescrito por hijos"""
        return f"Procesando con {self.nombre}"
    
    def reportar(self):
        """Método que todos los agentes tienen"""
        return f"Soy {self.nombre} (v{self.version})"


# ════════════════════════════════════════════════════════════
# PARTE 2: CLASES HIJAS (heredan del padre)
# ════════════════════════════════════════════════════════════

class ClasificadorProductos(Agente):
    """HIJO 1 - Hereda de Agente + agrega su propia funcionalidad"""
    
    def __init__(self, nombre, version, categorias):
        """Constructor hijo"""
        super().__init__(nombre, version)  # ← LLAMA al constructor del padre
        self.categorias = categorias        # ← AGREGA su propio atributo
        print(f"  └─ Categorías disponibles: {categorias}")
    
    def procesar(self):
        """Sobrescribe procesar() del padre (POLIMORFISMO)"""
        return f"{self.nombre} clasificando en {self.categorias}"
    
    def clasificar(self, producto):
        """Método NUEVO (solo en esta clase)"""
        categoria = self.categorias[0]  # Elige primera categoría
        return f"'{producto}' → {categoria}"


class AgenteSoporte(Agente):
    """HIJO 2 - Hereda de Agente + agrega su propia funcionalidad"""
    
    def __init__(self, nombre, version, idiomas):
        """Constructor hijo"""
        super().__init__(nombre, version)  # ← LLAMA al constructor del padre
        self.idiomas = idiomas              # ← AGREGA su propio atributo
        print(f"  └─ Idiomas soportados: {idiomas}")
    
    def procesar(self):
        """Sobrescribe procesar() del padre (POLIMORFISMO)"""
        return f"{self.nombre} atendiendo en {self.idiomas}"
    
    def atender(self, cliente):
        """Método NUEVO (solo en esta clase)"""
        idioma = self.idiomas[0]
        return f"Atendiendo a '{cliente}' en {idioma}"


class AgenteFraude(Agente):
    """HIJO 3 - Hereda de Agente + agrega su propia funcionalidad"""
    
    def __init__(self, nombre, version, umbral_riesgo):
        """Constructor hijo"""
        super().__init__(nombre, version)  # ← LLAMA al constructor del padre
        self.umbral_riesgo = umbral_riesgo  # ← AGREGA su propio atributo
        print(f"  └─ Umbral de riesgo: {umbral_riesgo}%")
    
    def procesar(self):
        """Sobrescribe procesar() del padre (POLIMORFISMO)"""
        return f"{self.nombre} analizando fraude (umbral: {self.umbral_riesgo}%)"
    
    def detectar(self, transaccion):
        """Método NUEVO (solo en esta clase)"""
        riesgo = 45  # Simulado
        if riesgo > self.umbral_riesgo:
            return f"⚠️ ALERTA: {transaccion} es FRAUDE (riesgo: {riesgo}%)"
        else:
            return f"✓ SEGURO: {transaccion} es legítimo"


# ════════════════════════════════════════════════════════════
# PARTE 3: USO PRÁCTICO
# ════════════════════════════════════════════════════════════

print("=" * 70)
print("EJERCICIO 1: HERENCIA EN ACCIÓN")
print("=" * 70)
print()

# Crear instancias (objetos)
print("CREANDO AGENTES:")
print("-" * 70)

clf = ClasificadorProductos("Clasificador-MELI", "1.0", ["ROPA", "ELECTRÓNICA", "HOGAR"])
soporte = AgenteSoporte("Support-Bot", "2.1", ["español", "inglés", "portugués"])
fraude = AgenteFraude("Fraude-Detector", "1.5", 50)

print()

# ════════════════════════════════════════════════════════════
# DEMOSTRACIÓN 1: MÉTODOS DEL PADRE (heredados)
# ════════════════════════════════════════════════════════════

print("MÉTODO DEL PADRE (todos lo heredan):")
print("-" * 70)

print(f"clf.reportar()    → {clf.reportar()}")
print(f"soporte.reportar() → {soporte.reportar()}")
print(f"fraude.reportar()  → {fraude.reportar()}")

print()

# ════════════════════════════════════════════════════════════
# DEMOSTRACIÓN 2: POLIMORFISMO (mismo método, diferente resultado)
# ════════════════════════════════════════════════════════════

print("POLIMORFISMO - procesar() hace diferente en cada clase:")
print("-" * 70)

print(f"clf.procesar()    → {clf.procesar()}")
print(f"soporte.procesar() → {soporte.procesar()}")
print(f"fraude.procesar()  → {fraude.procesar()}")

print()

# ════════════════════════════════════════════════════════════
# DEMOSTRACIÓN 3: MÉTODOS PROPIOS (específicos de cada clase)
# ════════════════════════════════════════════════════════════

print("MÉTODOS PROPIOS (específicos de cada clase):")
print("-" * 70)

print(f"clf.clasificar('Zapatillas')      → {clf.clasificar('Zapatillas')}")
print(f"soporte.atender('Juan')            → {soporte.atender('Juan')}")
print(f"fraude.detectar('Compra $5000')    → {fraude.detectar('Compra $5000')}")

print()

# ════════════════════════════════════════════════════════════
# DEMOSTRACIÓN 4: LO MÁGICO - POLIMORFISMO EN ACCIÓN
# ════════════════════════════════════════════════════════════

print("LO MÁGICO: MISMO CÓDIGO, MÚLTIPLES COMPORTAMIENTOS")
print("-" * 70)

# Lista con todos los agentes
agentes = [clf, soporte, fraude]

# MISMO LOOP para TODOS (cada uno hace lo suyo)
print("Llamando procesar() para TODOS:")
for agente in agentes:
    print(f"  → {agente.procesar()}")

print()
print("=" * 70)
print("CONCLUSIÓN:")
print("=" * 70)
print("✓ Herencia: Todos heredan de Agente")
print("✓ Polimorfismo: procesar() hace diferente en cada uno")
print("✓ Reutilización: No repetimos __init__, reportar()")
print("✓ Extensibilidad: Fácil agregar nuevos agentes")
print("=" * 70)
