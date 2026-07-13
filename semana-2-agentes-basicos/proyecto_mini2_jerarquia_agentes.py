# PROYECTO MINI 2: JERARQUÍA DE AGENTES
# Tema: Herencia + Polimorfismo + Encapsulación + Reflexión Auditable

# ════════════════════════════════════════
# PARTE 1: Clase padre (estructura común)
# ════════════════════════════════════════

class AgenteAnalisis:
    """Clase padre: estructura común para todos los agentes de análisis."""

    def __init__(self, nombre_agente):
        self.nombre_agente = nombre_agente
        self._casos_procesados = 0

    def procesar(self, dato):
        raise NotImplementedError("Cada hijo implementa su propia lógica")


# ════════════════════════════════════════
# PARTE 2: AgenteAtencionCliente (hereda y sobrescribe + polimorfismo)
# ════════════════════════════════════════

class AgenteAtencionCliente(AgenteAnalisis):
    """Evalúa reclamos y decide si son críticos, con reflexión auditable."""

    PALABRAS_CRITICAS = ["reembolso", "estafa", "urgente"]

    def __init__(self, nombre_agente):
        super().__init__(nombre_agente)
        self.__historial_por_cliente = {}

    def procesar(self, dato):
        # dato = {"cliente": "cliente_123", "reclamo": "texto del reclamo"}
        cliente = dato["cliente"]
        reclamo = dato["reclamo"]

        self._casos_procesados += 1
        reclamo_lower = reclamo.lower()

        self.__historial_por_cliente[cliente] = self.__historial_por_cliente.get(cliente, 0) + 1
        cantidad_reclamos = self.__historial_por_cliente[cliente]

        palabras_detectadas = [p for p in self.PALABRAS_CRITICAS if p in reclamo_lower]
        es_reincidente = cantidad_reclamos >= 3

        print(f"🧠 Pensamiento [{self.nombre_agente}]:")
        print(f"   - Cliente: {cliente} | Reclamos previos: {cantidad_reclamos}")
        print(f"   - Palabras críticas detectadas: {palabras_detectadas if palabras_detectadas else 'ninguna'}")
        print(f"   - ¿Reincidente (3+)?: {'Sí' if es_reincidente else 'No'}")

        if palabras_detectadas or es_reincidente:
            motivo = []
            if palabras_detectadas:
                motivo.append(f"contiene palabra(s) crítica(s): {palabras_detectadas}")
            if es_reincidente:
                motivo.append(f"cliente reincidente ({cantidad_reclamos} reclamos)")
            print(f"   → Conclusión: CRÍTICO, porque {' y '.join(motivo)}")
            return "CRÍTICO"
        else:
            print(f"   → Conclusión: NORMAL, no cumple ninguna condición de alerta")
            return "NORMAL"

    def ver_casos_procesados(self):
        return self._casos_procesados


# ════════════════════════════════════════
# DEMOSTRACIÓN / USO
# ════════════════════════════════════════

agente = AgenteAtencionCliente("Agente-Atencion-001")

print("--- Reclamo 1 ---")
agente.procesar({"cliente": "cliente_123", "reclamo": "El producto llegó roto, quiero atención"})
print()

print("--- Reclamo 2 ---")
agente.procesar({"cliente": "cliente_456", "reclamo": "Necesito un reembolso urgente, esto fue una estafa"})
print()

print("--- Reclamo 3 (mismo cliente_123, 3ra vez) ---")
agente.procesar({"cliente": "cliente_123", "reclamo": "Sigo esperando respuesta"})
agente.procesar({"cliente": "cliente_123", "reclamo": "Otra vez sin respuesta"})
agente.procesar({"cliente": "cliente_123", "reclamo": "Van 3 veces que reclamo lo mismo"})

# ════════════════════════════════════════
# PARTE 3: AgenteInventario
# ════════════════════════════════════════

class AgenteInventario(AgenteAnalisis):
    """Evalúa niveles de stock y detecta riesgo de quiebre, con reflexión auditable."""

    STOCK_MINIMO = 10
    UMBRAL_ALTA_ROTACION = 70  # criterio MELI: >70 ventas/semana = alta rotación

    def __init__(self, nombre_agente):
        super().__init__(nombre_agente)
        self.__historial_stock = {}  # privado: {producto: [lista de stocks registrados]}

    def procesar(self, dato):
        # dato = {"producto": "Auriculares X", "stock_actual": 5, "ventas_ultima_semana": 40}
        producto = dato["producto"]
        stock_actual = dato["stock_actual"]
        ventas_semana = dato["ventas_ultima_semana"]

        self._casos_procesados += 1

        self.__historial_stock.setdefault(producto, []).append(stock_actual)

        stock_bajo = stock_actual < self.STOCK_MINIMO
        alta_rotacion = ventas_semana > self.UMBRAL_ALTA_ROTACION

        print(f"🧠 Pensamiento [{self.nombre_agente}]:")
        print(f"   - Producto: {producto} | Stock actual: {stock_actual}")
        print(f"   - ¿Stock bajo (< {self.STOCK_MINIMO})?: {'Sí' if stock_bajo else 'No'}")
        print(f"   - Ventas última semana: {ventas_semana} | ¿Alta rotación (>{self.UMBRAL_ALTA_ROTACION})?: {'Sí' if alta_rotacion else 'No'}")

        if stock_bajo and alta_rotacion:
            print(f"   → Conclusión: CRÍTICO, porque hay quiebre inminente Y alta rotación")
            return "CRÍTICO"
        elif stock_bajo:
            print(f"   → Conclusión: QUIEBRE INMINENTE, stock por debajo del mínimo")
            return "QUIEBRE INMINENTE"
        else:
            print(f"   → Conclusión: NORMAL, stock suficiente")
            return "NORMAL"

    def ver_historial_producto(self, producto):
        return self.__historial_stock.get(producto, [])
    
    # ════════════════════════════════════════
# DEMOSTRACIÓN — AgenteInventario
# ════════════════════════════════════════

agente_inventario = AgenteInventario("Agente-Inventario-001")

print("--- Producto 1 (stock ok) ---")
agente_inventario.procesar({"producto": "Mouse Inalámbrico", "stock_actual": 50, "ventas_ultima_semana": 20})
print()

print("--- Producto 2 (quiebre, sin alta rotación) ---")
agente_inventario.procesar({"producto": "Teclado Mecánico", "stock_actual": 3, "ventas_ultima_semana": 15})
print()

print("--- Producto 3 (crítico: quiebre + alta rotación) ---")
agente_inventario.procesar({"producto": "Auriculares Bluetooth", "stock_actual": 5, "ventas_ultima_semana": 95})

# ════════════════════════════════════════
# PARTE 4: AgenteVentas
# ════════════════════════════════════════

class AgenteVentas(AgenteAnalisis):
    """Evalúa variación de ventas semana a semana, con reflexión auditable."""

    UMBRAL_CAIDA = -20      # % de caída que dispara alerta (criterio MELI)
    UMBRAL_PICO = 40        # % de suba que dispara alerta (criterio MELI)

    def __init__(self, nombre_agente):
        super().__init__(nombre_agente)
        self.__historial_ventas = {}  # privado: {producto: [ventas registradas]}

    def procesar(self, dato):
        # dato = {"producto": "Auriculares X", "ventas_semana_actual": 40, "ventas_semana_anterior": 100}
        producto = dato["producto"]
        ventas_actual = dato["ventas_semana_actual"]
        ventas_anterior = dato["ventas_semana_anterior"]

        self._casos_procesados += 1
        self.__historial_ventas.setdefault(producto, []).append(ventas_actual)

        variacion_pct = ((ventas_actual - ventas_anterior) / ventas_anterior) * 100 if ventas_anterior > 0 else 0

        print(f"🧠 Pensamiento [{self.nombre_agente}]:")
        print(f"   - Producto: {producto} | Semana actual: {ventas_actual} | Semana anterior: {ventas_anterior}")
        print(f"   - Variación: {variacion_pct:.1f}%")

        if variacion_pct <= self.UMBRAL_CAIDA:
            print(f"   → Conclusión: CAÍDA DE VENTAS, variación por debajo de {self.UMBRAL_CAIDA}%")
            return "CAÍDA DE VENTAS"
        elif variacion_pct >= self.UMBRAL_PICO:
            print(f"   → Conclusión: PICO DE DEMANDA, variación por encima de {self.UMBRAL_PICO}%")
            return "PICO DE DEMANDA"
        else:
            print(f"   → Conclusión: NORMAL, variación dentro de rango esperado")
            return "NORMAL"

    def ver_historial_producto(self, producto):
        return self.__historial_ventas.get(producto, [])
    
    # ════════════════════════════════════════
# DEMOSTRACIÓN — AgenteVentas
# ════════════════════════════════════════

agente_ventas = AgenteVentas("Agente-Ventas-001")

print("--- Producto 1 (caída fuerte) ---")
agente_ventas.procesar({"producto": "Cargador USB-C", "ventas_semana_actual": 60, "ventas_semana_anterior": 100})
print()

print("--- Producto 2 (pico de demanda) ---")
agente_ventas.procesar({"producto": "Ventilador Portátil", "ventas_semana_actual": 150, "ventas_semana_anterior": 100})
print()

print("--- Producto 3 (normal) ---")
agente_ventas.procesar({"producto": "Funda de Celular", "ventas_semana_actual": 95, "ventas_semana_anterior": 100})

# ════════════════════════════════════════
# DEMOSTRACIÓN INTEGRADA: Los 3 agentes en acción
# ════════════════════════════════════════

agente_atencion = AgenteAtencionCliente("Agente-Atencion-001")
agente_inventario = AgenteInventario("Agente-Inventario-001")
agente_ventas = AgenteVentas("Agente-Ventas-001")

# Cada agente recibe su propio dato con su propia estructura,
# pero TODOS se llaman igual: agente.procesar(dato)

casos = [
    (agente_atencion, {"cliente": "cliente_789", "reclamo": "Necesito reembolso urgente"}),
    (agente_inventario, {"producto": "Auriculares Bluetooth", "stock_actual": 5, "ventas_ultima_semana": 95}),
    (agente_ventas, {"producto": "Cargador USB-C", "ventas_semana_actual": 60, "ventas_semana_anterior": 100}),
]

for agente, dato in casos:
    print(f"=== Procesando con {agente.nombre_agente} ===")
    resultado = agente.procesar(dato)
    print(f"Resultado: {resultado}\n")