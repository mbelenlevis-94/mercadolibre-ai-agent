# EJERCICIO 3: Clasificador de Productos - Agente Reactivo (CON REGEX)
# Tema: Clasificación automática con búsqueda de palabras exactas

import re  # ← IMPORTAR REGEX

# === DATASET: Productos reales ===
productos = [
    {
        "id": 1,
        "nombre": "Zapatillas Nike Deportivas",
        "descripcion": "Zapatillas deportivas Nike, color rojo, talle 42, excelente para correr",
        "precio": 2500
    },
    {
        "id": 2,
        "nombre": "Samsung Galaxy A12",
        "descripcion": "Teléfono Samsung Galaxy A12, 128GB almacenamiento, pantalla AMOLED 6.5 pulgadas",
        "precio": 15000
    },
    {
        "id": 3,
        "nombre": "Notebook HP Pavilion",
        "descripcion": "Laptop HP Pavilion 15 pulgadas, procesador Intel i5, 8GB RAM, SSD 256GB",
        "precio": 45000
    },
    {
        "id": 4,
        "nombre": "Remera Adidas",
        "descripcion": "Remera deportiva Adidas, algodón, color azul, talle M, marca Adidas",
        "precio": 800
    },
    {
        "id": 5,
        "nombre": "Auriculares JBL",
        "descripcion": "Auriculares inalámbricos JBL, Bluetooth 5.0, batería 30 horas, color negro",
        "precio": 3500
    }
]

# === DICCIONARIO DE CLASIFICACIÓN ===
# Palabras clave → Categoría
palabras_clave = {
    "ELECTRÓNICA": ["teléfono", "samsung", "iphone", "laptop", "notebook", "computadora", "auriculares", "jbl", "lg", "sony"],
    "ROPA": ["zapatillas", "remera", "pantalón", "camiseta", "ropa", "nike", "adidas", "puma", "deportivas"],
    "HOGAR": ["lámpara", "almohada", "cortina", "alfombra", "sillón", "mesa", "silla", "espejo"],
    "DEPORTES": ["balón", "pelota", "raqueta", "bicicleta", "patineta", "skateboard"]
}

# === FUNCIÓN CLASIFICADORA CON REGEX ===
def clasificar_producto(descripcion):
    """
    Lee descripción del producto y lo clasifica en una categoría.
    REGEX: Busca palabras COMPLETAS, no substrings
    
    \b = límite de palabra (inicio o fin)
    r'' = raw string (no interpreta caracteres especiales)
    """
    descripcion_lower = descripcion.lower()
    
    # Buscar en cada categoría
    for categoria, palabras in palabras_clave.items():
        for palabra in palabras:
            # REGEX: \b palabra \b = palabra exacta (aislada)
            patron = r'\b' + palabra + r'\b'
            if re.search(patron, descripcion_lower):
                return categoria, palabra  # Retorna categoría Y palabra encontrada
    
    # Si no encuentra coincidencia
    return "OTROS", "ninguna"

# === EJECUTAR CLASIFICACIÓN ===
print("=" * 90)
print("CLASIFICADOR DE PRODUCTOS - AGENTE REACTIVO (CON REGEX)")
print("=" * 90)
print()

# Contador de estadísticas
clasificaciones = {}
total_productos = len(productos)

# Procesar cada producto
for producto in productos:
    
    # PERCEPCIÓN: Leer descripción
    descripcion = producto["descripcion"]
    
    # DECISIÓN: Clasificar
    categoria, palabra_encontrada = clasificar_producto(descripcion)
    
    # ACCIÓN: Mostrar resultado
    print(f"ID: {producto['id']}")
    print(f"Nombre: {producto['nombre']}")
    print(f"Descripción: {descripcion}")
    print(f"Precio: ${producto['precio']}")
    print(f"✓ Clasificación: {categoria} (palabra: '{palabra_encontrada}')")
    print("-" * 90)
    
    # Contar categorías
    if categoria not in clasificaciones:
        clasificaciones[categoria] = 0
    clasificaciones[categoria] += 1

# === ANÁLISIS DE RESULTADOS ===
print()
print("=" * 90)
print("RESUMEN DE CLASIFICACIONES")
print("=" * 90)
print(f"Total de productos procesados: {total_productos}")
print()
print("Distribución por categoría:")
for categoria, cantidad in sorted(clasificaciones.items()):
    porcentaje = (cantidad / total_productos) * 100  # ← AUTOMÁTICO
    print(f"  {categoria}: {cantidad} productos ({porcentaje:.1f}%)")

print()
print("=" * 90)
print("NOTA: Con REGEX, 'lg' en 'algodón' NO se encuentra (busca palabra completa)")
print("=" * 90)