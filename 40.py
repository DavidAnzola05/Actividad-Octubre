import time
import functools
import random
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger_DAAC = logging.getLogger('retry_app_DAAC')

def retry_with_exponential_backoff_DAAC(max_retries_DAAC, initial_delay_DAAC=1, exponent_DAAC=2):
    def decorator_DAAC(func_DAAC):
        @functools.wraps(func_DAAC)
        def wrapper_DAAC(*args, **kwargs):
            delay_DAAC = initial_delay_DAAC
            for intento_DAAC in range(1, max_retries_DAAC + 1):
                try:
                    logger_DAAC.info(f"Intento {intento_DAAC}/{max_retries_DAAC} para '{func_DAAC.__name__}'...")
                    return func_DAAC(*args, **kwargs)
                except Exception as e_DAAC:
                    logger_DAAC.warning(f"Fallo en intento {intento_DAAC} para '{func_DAAC.__name__}': {e_DAAC}")
                    if intento_DAAC < max_retries_DAAC:
                        espera_DAAC = delay_DAAC + random.uniform(0, 0.5 * delay_DAAC)
                        logger_DAAC.info(f"Reintentando en {espera_DAAC:.2f} segundos...")
                        time.sleep(espera_DAAC)
                        delay_DAAC *= exponent_DAAC
                    else:
                        logger_DAAC.error(f"Todos los {max_retries_DAAC} intentos fallaron para '{func_DAAC.__name__}'.")
                        raise
        return wrapper_DAAC
    return decorator_DAAC

class ServicioSimulado_DAAC:
    def __init__(self, prob_fallo_DAAC=0.7):
        self.prob_fallo_DAAC = prob_fallo_DAAC
        self.contador_llamadas_DAAC = 0

    @retry_with_exponential_backoff_DAAC(max_retries_DAAC=5, initial_delay_DAAC=0.5, exponent_DAAC=2)
    def realizar_llamada_api_DAAC(self, endpoint_DAAC):
        self.contador_llamadas_DAAC += 1
        if random.random() < self.prob_fallo_DAAC:
            if self.contador_llamadas_DAAC < 4:
                raise ConnectionError(f"Fallo temporal de red al {endpoint_DAAC}")
        logger_DAAC.info(f"Llamada API a {endpoint_DAAC} exitosa en el intento {self.contador_llamadas_DAAC}!")
        self.contador_llamadas_DAAC = 0
        return f"Datos de {endpoint_DAAC}"

print("\n--- Demostrando Retry con Backoff Exponencial ---")

servicio_DAAC = ServicioSimulado_DAAC(prob_fallo_DAAC=0.7)
print("\n--- Escenario 1: Operación que eventualmente tiene éxito ---")
try:
    datos_DAAC = servicio_DAAC.realizar_llamada_api_DAAC("/usuarios")
    print(f"Éxito: {datos_DAAC}")
except Exception as e_DAAC:
    print(f"Fallo total: {e_DAAC}")

servicio_persistente_DAAC = ServicioSimulado_DAAC(prob_fallo_DAAC=0.95)
print("\n--- Escenario 2: Operación que falla persistentemente ---")
try:
    datos_persistente_DAAC = servicio_persistente_DAAC.realizar_llamada_api_DAAC("/productos")
    print(f"Éxito: {datos_persistente_DAAC}")
except Exception as e_DAAC:
    print(f"Fallo total: {e_DAAC}")

print("\n--- Fin de la demostración de reintentos ---")
