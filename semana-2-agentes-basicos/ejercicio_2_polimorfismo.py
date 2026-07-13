class Notificador:
    """Clase padre: define la interfaz común que todos los canales comparten."""

    def __init__(self, destinatario):
        self.destinatario = destinatario

    def enviar(self, mensaje):
         raise NotImplementedError  # cada hijo sobrescribe esto (override)


class NotificadorEmail(Notificador):
    def enviar(self, mensaje):
        print(f"Para: {self.destinatario} | Asunto: Actualización de tu envío")
        print(f"{mensaje}")


class NotificadorWhatsApp(Notificador):
    def enviar(self, mensaje):
        print(f"💬 WhatsApp a {self.destinatario}: {mensaje[:160]}")


class NotificadorPush(Notificador):
    def enviar(self, mensaje):
        print(f"🔔 {self.destinatario}, tenés una notificación: {mensaje}")

class NotificadorTelegram(Notificador):
    def enviar(self, mensaje):
        print(f"Enviar mensaje a {self.destinatario}: {mensaje[:50]}")


# --- Demostración del polimorfismo ---
canales = [
    NotificadorEmail("belen@mail.com"),
    NotificadorWhatsApp("+54 11 3217-1980"),
    NotificadorPush("App Mercado Libre"),
    NotificadorTelegram("MiAliasEsBelen")
]

for canal in canales:
    canal.enviar("Tu paquete está en camino 🚚")