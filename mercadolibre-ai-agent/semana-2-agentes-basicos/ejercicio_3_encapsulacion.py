# EJERCICIO 3: ENCAPSULACIÓN
# Tema: Público / Protegido / Privado en una clase de Agente

# ════════════════════════════════════════
# PARTE 1: Clase con los 3 niveles de acceso
# ════════════════════════════════════════

class AgenteFraude:
    """Agente que evalúa transacciones y mantiene un score de riesgo."""

    def __init__(self, nombre):
        self.nombre = nombre                # público
        self._transacciones_revisadas = 0   # protegido
        self.__score_riesgo = 0             # privado

    # ════════════════════════════════════════
    # PARTE 2: Métodos que controlan el acceso al privado
    # ════════════════════════════════════════

    def evaluar_transaccion(self, monto):
        self._transacciones_revisadas += 1
        if monto > 5000:
            self.__score_riesgo += 10
        else:
            self.__score_riesgo += 1
        if self._transacciones_revisadas > 10:
            self.__score_riesgo += 5
    def ver_score(self):
        return self.__score_riesgo


# ════════════════════════════════════════
# DEMOSTRACIÓN / USO
# ════════════════════════════════════════

agente = AgenteFraude("Agente-001")

agente.evaluar_transaccion(8000)
agente.evaluar_transaccion(200)
agente.evaluar_transaccion(15000)

print(f"Transacciones revisadas: {agente._transacciones_revisadas}")  # técnicamente accesible
print(f"Score de riesgo: {agente.ver_score()}")                       # forma correcta

# Esto daría error:
# print(agente.__score_riesgo)