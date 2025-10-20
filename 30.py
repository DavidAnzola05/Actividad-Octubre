from abc import ABC, abstractmethod

class Notificacion_DAAC(ABC):
    def __init__(self, destinatario_DAAC, mensaje_DAAC):
        if not isinstance(destinatario_DAAC, str) or not destinatario_DAAC.strip():
            raise ValueError("El destinatario no puede estar vacío.")
        if not isinstance(mensaje_DAAC, str) or not mensaje_DAAC.strip():
            raise ValueError("El mensaje no puede estar vacío.")
        self.destinatario_DAAC = destinatario_DAAC
        self.mensaje_DAAC = mensaje_DAAC

    @abstractmethod
    def enviar_DAAC(self):
        pass

    def mostrar_previsualizacion_DAAC(self):
        return f"Previsualización para {self.destinatario_DAAC}: '{self.mensaje_DAAC[:50]}...'"


class NotificacionEmail_DAAC(Notificacion_DAAC):
    def __init__(self, destinatario_DAAC, mensaje_DAAC, asunto_DAAC, remitente_DAAC="no-reply@ejemplo.com"):
        super().__init__(destinatario_DAAC, mensaje_DAAC)
        if not isinstance(asunto_DAAC, str) or not asunto_DAAC.strip():
            raise ValueError("El asunto no puede estar vacío.")
        self.asunto_DAAC = asunto_DAAC
        self.remitente_DAAC = remitente_DAAC

    def enviar_DAAC(self):
        print(f"\n--- Enviando Email ---")
        print(f"De: {self.remitente_DAAC}")
        print(f"Para: {self.destinatario_DAAC}")
        print(f"Asunto: {self.asunto_DAAC}")
        print(f"Mensaje: {self.mensaje_DAAC}")
        print("Email enviado exitosamente.")


class NotificacionSMS_DAAC(Notificacion_DAAC):
    def __init__(self, destinatario_DAAC, mensaje_DAAC):
        if not destinatario_DAAC.isdigit() or len(destinatario_DAAC) < 7:
            raise ValueError("El destinatario de SMS debe ser un número de teléfono válido.")
        super().__init__(destinatario_DAAC, mensaje_DAAC)

    def enviar_DAAC(self):
        print(f"\n--- Enviando SMS ---")
        print(f"A: {self.destinatario_DAAC}")
        print(f"Mensaje: {self.mensaje_DAAC[:160]}...")
        print("SMS enviado exitosamente.")


class NotificacionPush_DAAC(Notificacion_DAAC):
    def __init__(self, destinatario_DAAC, mensaje_DAAC, dispositivo_id_DAAC):
        super().__init__(destinatario_DAAC, mensaje_DAAC)
        if not isinstance(dispositivo_id_DAAC, str) or not dispositivo_id_DAAC.strip():
            raise ValueError("El ID del dispositivo no puede estar vacío.")
        self.dispositivo_id_DAAC = dispositivo_id_DAAC

    def enviar_DAAC(self):
        print(f"\n--- Enviando Notificación Push ---")
        print(f"Usuario: {self.destinatario_DAAC} (Dispositivo ID: {self.dispositivo_id_DAAC})")
        print(f"Alerta: {self.mensaje_DAAC}")
        print("Notificación Push enviada exitosamente.")


def despachar_notificacion_DAAC(notificacion_DAAC):
    print(f"Previsualizando: {notificacion_DAAC.mostrar_previsualizacion_DAAC()}")
    notificacion_DAAC.enviar_DAAC()


notificacion_bienvenida_DAAC = NotificacionEmail_DAAC(
    "usuario@ejemplo.com",
    "¡Bienvenido a nuestra plataforma! Gracias por registrarte. Esperamos que disfrutes de todas nuestras características.",
    "Bienvenido a la Plataforma"
)

notificacion_alerta_sms_DAAC = NotificacionSMS_DAAC(
    "612345678",
    "Su paquete ha sido entregado exitosamente. Código de seguimiento: ABC123XYZ. ¡Gracias por su compra!"
)

notificacion_actualizacion_app_DAAC = NotificacionPush_DAAC(
    "moviluser@ejemplo.com",
    "¡Nueva actualización disponible! Mejora de rendimiento y nuevas características te esperan.",
    "dev123abc456"
)

despachar_notificacion_DAAC(notificacion_bienvenida_DAAC)
despachar_notificacion_DAAC(notificacion_alerta_sms_DAAC)
despachar_notificacion_DAAC(notificacion_actualizacion_app_DAAC)

print("\n--- Pruebas de validación ---")
try:
    NotificacionEmail_DAAC("", "Mensaje", "Asunto")
except ValueError as e:
    print(f"Error esperado: {e}")
try:
    NotificacionSMS_DAAC("no-es-un-numero", "Mensaje")
except ValueError as e:
    print(f"Error esperado: {e}")
