# EJERCICIO 4: Clasificador de Productos - Agente Deliberativo
# Tema: Agente que APRENDE de clasificaciones previas (con memoria)

class ClasificadorInteligente:
    """
    Agente Deliberativo: Mantiene memoria y aprende patrones
    Mejora sus clasificaciones con el tiempo
    """
    
    def __init__(self):
        """Inicializar el agente con memoria vacía"""
        self.historial = []  # Historial de clasificaciones
        self.patrones = {}   # Patrones aprendidos: palabra → categoría
        
        # Palabras clave iniciales (conocimiento base)
        self.palabras_clave = {
            "ELECTRÓNICA": ["teléfono", "samsung", "iphone", "laptop", "notebook", "computadora", "auriculares", "jbl", "pantalla", "procesador", "memoria", "ssd"],
            "ROPA": ["zapatillas", "remera", "pantalón", "camiseta", "ropa", "nike", "adidas", "puma", "deportivas", "algodón", "talle"],
            "HOGAR": ["lámpara", "almohada", "cortina", "alfombra", "sillón", "mesa", "silla", "espejo"],
            "DEPORTES": ["balón", "pelota", "raqueta", "bicicleta", "patineta", "skateboard"]
        }
    
    def aprender(self, palabra, categoria):
        """
        Guardar un patrón aprendido
        Si vuelve a ver esa palabra, la clasifica así
        """
        palabra_lower = palabra.lower()
        if palabra_lower not in self.patrones:
            self.patrones[palabra_lower] = categoria
    
    def clasificar(self, descripcion, correccion=None):
        """
        Clasificar producto CON INTELIGENCIA:
        1. Busca en patrones aprendidos (memoria)
        2. Si no encuentra, busca en palabras clave
        3. Si le corriges, APRENDE de tu corrección
        """
        descripcion_lower = descripcion.lower()
        
        # PASO 1: Buscar en PATRONES APRENDIDOS (memoria)
        for palabra_aprendida, categoria in self.patrones.items():
            if palabra_aprendida in descripcion_lower:
                return categoria, "memoria"  # Aprendió de clasificación anterior
        
        # PASO 2: Buscar en palabras clave originales
        for categoria, palabras in self.palabras_clave.items():
            for palabra in palabras:
                if palabra in descripcion_lower:
                    return categoria, "palabra_clave"  # Encontró en diccionario
        
        return "OTROS", "desconocido"
    
    def registrar(self, producto_id, descripcion, categoria_real, categoria_predicha):
        """
        Registrar la clasificación en historial
        Si hay error, APRENDER de él
        """
        registro = {
            "id": producto_id,
            "descripcion": descripcion,
            "predicha": categoria_predicha,
            "real": categoria_real,
            "correcto": categoria_predicha == categoria_real
        }
        
        self.historial.append(registro)
        
        # Si la clasificación fue INCORRECTA, APRENDER
        if not registro["correcto"]:
            # Extraer palabras clave y aprender para próxima vez
            palabras = descripcion.lower().split()
            for palabra in palabras:
                if len(palabra) > 3:  # Solo palabras largas
                    self.aprender(palabra, categoria_real)
    
    def estadisticas(self):
        """Calcular accuracy (precisión) del agente"""
        if not self.historial:
            return 0
        
        correctas = sum(1 for r in self.historial if r["correcto"])
        total = len(self.historial)
        accuracy = (correctas / total) * 100
        
        return accuracy

# === DATASET ===
productos = [
    {"id": 1, "nombre": "Zapatillas Nike", "descripcion": "Zapatillas deportivas Nike, color rojo, talle 42", "categoria_real": "ROPA"},
    {"id": 2, "nombre": "Samsung Galaxy A12", "descripcion": "Teléfono Samsung Galaxy A12, 128GB, pantalla AMOLED", "categoria_real": "ELECTRÓNICA"},
    {"id": 3, "nombre": "Notebook HP", "descripcion": "Laptop HP Pavilion, procesador Intel i5, 8GB RAM", "categoria_real": "ELECTRÓNICA"},
    {"id": 4, "nombre": "Remera Adidas", "descripcion": "Remera deportiva Adidas, algodón, color azul, talle M", "categoria_real": "ROPA"},
    {"id": 5, "nombre": "Auriculares JBL", "descripcion": "Auriculares inalámbricos JBL, Bluetooth 5.0, batería 30 horas", "categoria_real": "ELECTRÓNICA"}
]

# === EJECUTAR ===
print("=" * 90)
print("CLASIFICADOR INTELIGENTE - AGENTE DELIBERATIVO CON MEMORIA")
print("=" * 90)
print()

# Crear agente
agente = ClasificadorInteligente()

# Clasificar productos
print("RONDA 1: Clasificación inicial (sin memoria)")
print("-" * 90)

for producto in productos:
    categoria_predicha, fuente = agente.clasificar(producto["descripcion"])
    agente.registrar(
        producto["id"],
        producto["descripcion"],
        producto["categoria_real"],
        categoria_predicha
    )
    
    # Mostrar resultado
    estado = "✅ CORRECTO" if categoria_predicha == producto["categoria_real"] else "❌ ERROR"
    print(f"ID {producto['id']}: Predicción: {categoria_predicha} (fuente: {fuente}) | Real: {producto['categoria_real']} {estado}")

print()
accuracy_1 = agente.estadisticas()
print(f"Accuracy después de RONDA 1: {accuracy_1:.1f}%")
print(f"Patrones aprendidos: {len(agente.patrones)}")

# === SIMULAR SEGUNDA RONDA CON NUEVO PRODUCTO ===
print()
print("=" * 90)
print("RONDA 2: Nuevo producto (el agente usa memoria)")
print("-" * 90)

nuevo_producto = {
    "id": 6,
    "nombre": "Remera Nike",
    "descripcion": "Remera deportiva Nike, algodón, talla L, color negro",
    "categoria_real": "ROPA"
}

categoria_predicha, fuente = agente.clasificar(nuevo_producto["descripcion"])
agente.registrar(
    nuevo_producto["id"],
    nuevo_producto["descripcion"],
    nuevo_producto["categoria_real"],
    categoria_predicha
)

estado = "✅ CORRECTO" if categoria_predicha == nuevo_producto["categoria_real"] else "❌ ERROR"
print(f"Nuevo producto - Predicción: {categoria_predicha} (fuente: {fuente}) | Real: {nuevo_producto['categoria_real']} {estado}")

accuracy_2 = agente.estadisticas()
print()
print(f"Accuracy después de RONDA 2: {accuracy_2:.1f}%")
print(f"Patrones aprendidos: {len(agente.patrones)}")

# === RESUMEN FINAL ===
print()
print("=" * 90)
print("RESUMEN DEL APRENDIZAJE DEL AGENTE")
print("=" * 90)

correctas = sum(1 for r in agente.historial if r["correcto"])
total = len(agente.historial)

print(f"Total de clasificaciones: {total}")
print(f"Correctas: {correctas}")
print(f"Incorrectas: {total - correctas}")
print(f"Accuracy final: {accuracy_2:.1f}%")
print()
print("Patrones aprendidos (memoria del agente):")
for palabra, categoria in sorted(agente.patrones.items()):
    print(f"  '{palabra}' → {categoria}")

print()
print("=" * 90)
print("CONCLUSIÓN:")
print("Este agente DELIBERATIVO mantiene memoria y aprende de sus errores.")
print("Cada clasificación incorrecta mejora su precisión para el futuro.")
print("=" * 90)