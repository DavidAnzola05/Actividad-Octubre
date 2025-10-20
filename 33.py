from abc import ABC, abstractmethod

class Sujeto_DAAC(ABC):
    def __init__(self):
        self._observadores_DAAC = []
    def adjuntar_DAAC(self, observador_DAAC):
        self._observadores_DAAC.append(observador_DAAC)
    def desadjuntar_DAAC(self, observador_DAAC):
        self._observadores_DAAC.remove(observador_DAAC)
    def notificar_DAAC(self, mensaje_DAAC):
        for observador_DAAC in self._observadores_DAAC:
            observador_DAAC.actualizar_DAAC(mensaje_DAAC)

class Observador_DAAC(ABC):
    @abstractmethod
    def actualizar_DAAC(self, mensaje_DAAC):
        pass

class Tienda_DAAC(Sujeto_DAAC):
    def __init__(self, nombre_DAAC):
        super().__init__()
        self._nombre_DAAC = nombre_DAAC
        self._ultimas_noticias_DAAC = ""
    def nueva_noticia_DAAC(self, noticia_DAAC):
        self._ultimas_noticias_DAAC = f"[{self._nombre_DAAC}] Nueva noticia: {noticia_DAAC}"
        print(f"\n--- {self._ultimas_noticias_DAAC} ---")
        self.notificar_DAAC(self._ultimas_noticias_DAAC)

class UsuarioEmail_DAAC(Observador_DAAC):
    def __init__(self, nombre_DAAC, email_DAAC):
        self._nombre_DAAC = nombre_DAAC
        self._email_DAAC = email_DAAC
    def actualizar_DAAC(self, mensaje_DAAC):
        print(f"Email a {self._nombre_DAAC} ({self._email_DAAC}): {mensaje_DAAC}")

class UsuarioSMS_DAAC(Observador_DAAC):
    def __init__(self, nombre_DAAC, telefono_DAAC):
        self._nombre_DAAC = nombre_DAAC
        self._telefono_DAAC = telefono_DAAC
    def actualizar_DAAC(self, mensaje_DAAC):
        print(f"SMS a {self._nombre_DAAC} ({self._telefono_DAAC}): {mensaje_DAAC}")

class PanelAdmin_DAAC(Observador_DAAC):
    def __init__(self):
        self._logs_DAAC = []
    def actualizar_DAAC(self, mensaje_DAAC):
        self._logs_DAAC.append(f"LOG: {mensaje_DAAC}")
        print(f"Panel Admin ha registrado: {mensaje_DAAC}")
    def mostrar_logs_DAAC(self):
        print("\n--- Logs del Panel Admin ---")
        for log_DAAC in self._logs_DAAC:
            print(log_DAAC)

print("--- Demostrando Patrón Observer ---")
mi_tienda_DAAC = Tienda_DAAC("SuperOfertas Online")
usuario1_DAAC = UsuarioEmail_DAAC("Ana", "ana@ejemplo.com")
usuario2_DAAC = UsuarioSMS_DAAC("Pedro", "654321098")
panel_admin_DAAC = PanelAdmin_DAAC()
usuario3_DAAC = UsuarioEmail_DAAC("Marta", "marta@ejemplo.com")
mi_tienda_DAAC.adjuntar_DAAC(usuario1_DAAC)
mi_tienda_DAAC.adjuntar_DAAC(usuario2_DAAC)
mi_tienda_DAAC.adjuntar_DAAC(panel_admin_DAAC)
mi_tienda_DAAC.nueva_noticia_DAAC("¡Grandes descuentos en electrónica este fin de semana!")
mi_tienda_DAAC.adjuntar_DAAC(usuario3_DAAC)
mi_tienda_DAAC.nueva_noticia_DAAC("¡Nuevos productos de moda disponibles!")
mi_tienda_DAAC.desadjuntar_DAAC(usuario2_DAAC)
print("\nPedro (SMS) ha sido desaduntado.")
mi_tienda_DAAC.nueva_noticia_DAAC("¡Liquidación total por cambio de temporada!")
panel_admin_DAAC.mostrar_logs_DAAC()
