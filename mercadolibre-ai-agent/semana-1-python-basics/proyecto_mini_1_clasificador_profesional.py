# PROYECTO MINI 1: Agente Clasificador Profesional
# Tema: Clasificador inteligente con memoria, REGEX y OOP
# Portfolio: Mercado Libre

import re
from datetime import datetime

class ClasificadorProfesional:
    """
    Agente Deliberativo Profesional para clasificación de productos.
    - Usa REGEX para precisión
    - Mantiene memoria y aprende
    - Análisis estadístico completo
    - Interfaz profesional
    """
    
    def __init__(self, nombre_agente="Clasificador-v1"):
        """Inicializar agente profesional"""
        self.nombre = nombre_agente
        self.fecha_creacion = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        
        # Memoria
        self.historial = []
        self.patrones_aprendidos = {}
        self.errores = []
        
        # Palabras clave con REGEX
        self.categorias = {
            "ELECTRÓNICA": ["teléfono", "samsung", "iphone", "laptop", "notebook", "computadora", "auriculares", "jbl", "lg", "sony", "pantalla", "procesador"],
            "ROPA": ["zapatillas", "remera", "pantalón", "camiseta", "ropa", "nike", "adidas", "puma", "deportivas", "talle", "algodón"],
            "HOGAR": ["lámpara", "almohada", "cortina", "alfombra", "sillón", "mesa", "silla", "espejo"],
            "DEPORTES": ["balón", "pelota", "raqueta", "bicicleta", "patineta", "skateboard"]
        }
    
    def _buscar_con_regex(self, palabra, texto):
        """Busca palabra COMPLETA usando REGEX (no substring)"""
        patron = r'\b' + palabra + r'\b'
        return re.search(patron, texto.lower()) is not None
    
    def clasificar(self, descripcion, id_producto=None):
        """
        Clasificar producto inteligentemente.
        1. Busca en patrones aprendidos (memoria)
        2. Busca en palabras clave (con REGEX)
        3. Retorna categoría + fuente
        """
        descripcion_lower = descripcion.lower()
        
        # PASO 1: Buscar en patrones aprendidos
        for palabra_aprendida, categoria in self.patrones_aprendidos.items():
            if self._buscar_con_regex(palabra_aprendida, descripcion_lower):
                return categoria, "memoria"
        
        # PASO 2: Buscar en categorías (con REGEX)
        for categoria, palabras in self.categorias.items():
            for palabra in palabras:
                if self._buscar_con_regex(palabra, descripcion_lower):
                    return categoria, "palabra_clave"
        
        return "OTROS", "desconocido"
    
    def procesar_producto(self, producto, categoria_real=None):
        """
        Procesar un producto completo:
        - Clasificar
        - Registrar en historial
        - Si hay error, aprender
        """
        id_prod = producto.get("id")
        nombre = producto.get("nombre")
        descripcion = producto.get("descripcion")
        
        # Clasificar
        categoria_predicha, fuente = self.clasificar(descripcion, id_prod)
        
        # Crear registro
        registro = {
            "id": id_prod,
            "nombre": nombre,
            "descripcion": descripcion,
            "predicha": categoria_predicha,
            "real": categoria_real,
            "fuente": fuente,
            "correcto": categoria_predicha == categoria_real if categoria_real else None
        }
        
        self.historial.append(registro)
        
        # Si hay error, APRENDER
        if categoria_real and not registro["correcto"]:
            palabras = descripcion.lower().split()
            for palabra in palabras:
                if len(palabra) > 3:
                    self.patrones_aprendidos[palabra] = categoria_real
            
            self.errores.append({
                "id": id_prod,
                "predicha": categoria_predicha,
                "real": categoria_real
            })
        
        return registro
    
    def calcular_metricas(self):
        """Calcular métricas de precisión"""
        if not self.historial:
            return {"total": 0, "accuracy": 0}
        
        procesados = [r for r in self.historial if r["correcto"] is not None]
        if not procesados:
            return {"total": 0, "accuracy": 0}
        
        correctos = sum(1 for r in procesados if r["correcto"])
        total = len(procesados)
        accuracy = (correctos / total) * 100
        
        return {
            "total": total,
            "correctos": correctos,
            "incorrectos": total - correctos,
            "accuracy": accuracy,
            "patrones_aprendidos": len(self.patrones_aprendidos),
            "errores": len(self.errores)
        }
    
    def reporte_detallado(self):
        """Generar reporte profesional"""
        metricas = self.calcular_metricas()
        
        print("\n" + "=" * 100)
        print(f"REPORTE PROFESIONAL - {self.nombre}")
        print(f"Fecha: {self.fecha_creacion}")
        print("=" * 100)
        
        # Historial
        print("\n📊 HISTORIAL DE CLASIFICACIONES:")
        print("-" * 100)
        for registro in self.historial:
            estado = "✅" if registro["correcto"] else "❌" if registro["correcto"] is False else "⏳"
            print(f"{estado} ID {registro['id']:2d} | {registro['nombre']:30s} | Predicción: {registro['predicha']:15s} | Real: {registro['real'] if registro['real'] else 'N/A':15s} | Fuente: {registro['fuente']}")
        
        # Métricas
        print("\n" + "=" * 100)
        print("📈 MÉTRICAS DE RENDIMIENTO:")
        print("=" * 100)
        print(f"Total procesados: {metricas['total']}")
        print(f"Correctos: {metricas['correctos']}")
        print(f"Incorrectos: {metricas['incorrectos']}")
        print(f"Accuracy: {metricas['accuracy']:.1f}%")
        print(f"Patrones aprendidos: {metricas['patrones_aprendidos']}")
        print(f"Total errores: {metricas['errores']}")
        
        # Errores
        if self.errores:
            print("\n⚠️ ERRORES ENCONTRADOS:")
            print("-" * 100)
            for error in self.errores:
                print(f"  ID {error['id']}: Predicción '{error['predicha']}' vs Real '{error['real']}'")
        
        # Patrones aprendidos
        if self.patrones_aprendidos:
            print("\n🧠 PATRONES APRENDIDOS (Memoria):")
            print("-" * 100)
            for palabra, categoria in sorted(self.patrones_aprendidos.items()):
                print(f"  '{palabra}' → {categoria}")
        
        print("\n" + "=" * 100)

# === DATOS ===
productos_entrenamiento = [
    {"id": 1, "nombre": "Zapatillas Nike Deportivas", "descripcion": "Zapatillas deportivas Nike, color rojo, talle 42, excelente para correr", "categoria_real": "ROPA"},
    {"id": 2, "nombre": "Samsung Galaxy A12", "descripcion": "Teléfono Samsung Galaxy A12, 128GB almacenamiento, pantalla AMOLED 6.5 pulgadas", "categoria_real": "ELECTRÓNICA"},
    {"id": 3, "nombre": "Notebook HP Pavilion", "descripcion": "Laptop HP Pavilion 15 pulgadas, procesador Intel i5, 8GB RAM, SSD 256GB", "categoria_real": "ELECTRÓNICA"},
    {"id": 4, "nombre": "Remera Adidas", "descripcion": "Remera deportiva Adidas, algodón, color azul, talle M, marca Adidas", "categoria_real": "ROPA"},
    {"id": 5, "nombre": "Auriculares JBL", "descripcion": "Auriculares inalámbricos JBL, Bluetooth 5.0, batería 30 horas, color negro", "categoria_real": "ELECTRÓNICA"}
]

productos_prueba = [
    {"id": 6, "nombre": "Remera Nike", "descripcion": "Remera deportiva Nike, algodón, talla L, color negro", "categoria_real": "ROPA"},
    {"id": 7, "nombre": "Lámpara LED", "descripcion": "Lámpara LED inteligente, 16 millones de colores, control remoto", "categoria_real": "HOGAR"},
]

# === EJECUCIÓN ===
print("🚀 INICIANDO AGENTE CLASIFICADOR PROFESIONAL")
print("=" * 100)

# Crear agente
agente = ClasificadorProfesional(nombre_agente="Clasificador-MercadoLibre-v1.0")

# FASE 1: Entrenar
print("\n📚 FASE 1: ENTRENAR AGENTE (Productos conocidos)")
print("-" * 100)
for producto in productos_entrenamiento:
    registro = agente.procesar_producto(producto, producto["categoria_real"])
    print(f"✓ {producto['nombre']:30s} → {registro['predicha']:15s} ({registro['fuente']})")

# FASE 2: Probar con nuevos productos
print("\n🧪 FASE 2: PROBAR CON NUEVOS PRODUCTOS")
print("-" * 100)
for producto in productos_prueba:
    registro = agente.procesar_producto(producto, producto["categoria_real"])
    estado = "✅" if registro["correcto"] else "❌"
    print(f"{estado} {producto['nombre']:30s} → {registro['predicha']:15s} ({registro['fuente']})")

# REPORTE FINAL
agente.reporte_detallado()

print("\n✨ CONCLUSIÓN:")
print("Este agente PROFESIONAL demuestra:")
print("  ✓ OOP (clases y métodos)")
print("  ✓ REGEX (búsqueda precisa)")
print("  ✓ Aprendizaje (mejora con experiencia)")
print("  ✓ Análisis estadístico")
print("  ✓ Código escalable para producción")
print("=" * 100)