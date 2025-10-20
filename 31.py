import threading

class Configuracion_DAAC:
    _instancia_DAAC = None
    _bloqueo_DAAC = threading.Lock()
    
    def __new__(cls):
        if cls._instancia_DAAC is None:
            with cls._bloqueo_DAAC:
                if cls._instancia_DAAC is None:
                    cls._instancia_DAAC = super(Configuracion_DAAC, cls).__new__(cls)
                    cls._instancia_DAAC.ajustes_DAAC = {
                        "idioma": "es",
                        "tema": "oscuro",
                        "nivel_log": "INFO"
                    }
                    print("Instancia de Configuración creada.")
        return cls._instancia_DAAC

    def obtener_ajuste_DAAC(self, clave_DAAC):
        return self.ajustes_DAAC.get(clave_DAAC, "Ajuste no encontrado")

    def establecer_ajuste_DAAC(self, clave_DAAC, valor_DAAC):
        self.ajustes_DAAC[clave_DAAC] = valor_DAAC
        print(f"Ajuste '{clave_DAAC}' establecido a '{valor_DAAC}'.")

def usar_configuracion_DAAC(nombre_hilo_DAAC):
    config_DAAC = Configuracion_DAAC()
    print(f"[{nombre_hilo_DAAC}] Idioma actual: {config_DAAC.obtener_ajuste_DAAC('idioma')}")
    if nombre_hilo_DAAC == "Hilo Principal":
        config_DAAC.establecer_ajuste_DAAC("idioma", "en")
        config_DAAC.establecer_ajuste_DAAC("nivel_log", "DEBUG")
        print(f"[{nombre_hilo_DAAC}] Configuración actual: {config_DAAC.ajustes_DAAC}")

print("--- Demostrando Patrón Singleton ---")
config1_DAAC = Configuracion_DAAC()
config1_DAAC.establecer_ajuste_DAAC("tema", "claro")
config2_DAAC = Configuracion_DAAC()
print(f"¿Son config1 y config2 la misma instancia? {config1_DAAC is config2_DAAC}")
print(f"Idioma de config1: {config1_DAAC.obtener_ajuste_DAAC('idioma')}")
print(f"Tema de config2: {config2_DAAC.obtener_ajuste_DAAC('tema')}")

print("\n--- Demostrando Singleton en Multihilo ---")
hilo1_DAAC = threading.Thread(target=usar_configuracion_DAAC, args=("Hilo 1",))
hilo2_DAAC = threading.Thread(target=usar_configuracion_DAAC, args=("Hilo 2",))
hilo_principal_DAAC = threading.Thread(target=usar_configuracion_DAAC, args=("Hilo Principal",))
hilo1_DAAC.start()
hilo2_DAAC.start()
hilo_principal_DAAC.start()
hilo1_DAAC.join()
hilo2_DAAC.join()
hilo_principal_DAAC.join()

print("\nConfiguración final de la aplicación:")
final_config_DAAC = Configuracion_DAAC()
print(final_config_DAAC.ajustes_DAAC)
