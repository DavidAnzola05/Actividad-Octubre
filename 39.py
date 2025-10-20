import logging
import sys

logger_DAAC = logging.getLogger('mi_aplicacion_DAAC')
logger_DAAC.setLevel(logging.DEBUG)

formato_completo_DAAC = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
formato_simple_DAAC = logging.Formatter('%(levelname)s: %(message)s')

handler_consola_DAAC = logging.StreamHandler(sys.stdout)
handler_consola_DAAC.setLevel(logging.INFO)
handler_consola_DAAC.setFormatter(formato_simple_DAAC)

handler_archivo_DAAC = logging.FileHandler('aplicacion_DAAC.log')
handler_archivo_DAAC.setLevel(logging.DEBUG)
handler_archivo_DAAC.setFormatter(formato_completo_DAAC)

logger_DAAC.addHandler(handler_consola_DAAC)
logger_DAAC.addHandler(handler_archivo_DAAC)

print("--- Demostrando Sistema de Logging Avanzado ---")

def realizar_operacion_DAAC(valor_DAAC):
    logger_DAAC.debug(f"DEBUG: Intentando realizar operación con valor: {valor_DAAC}")
    try:
        resultado_DAAC = 100 / valor_DAAC
        logger_DAAC.info(f"INFO: Operación exitosa. Resultado: {resultado_DAAC}")
        if resultado_DAAC > 50:
            logger_DAAC.warning(f"WARNING: El resultado {resultado_DAAC} es inusualmente alto.")
    except ZeroDivisionError:
        logger_DAAC.error("ERROR: Intento de división por cero.")
        raise
    except Exception as e_DAAC:
        logger_DAAC.critical(f"CRITICAL: Ha ocurrido un error inesperado: {e_DAAC}", exc_info=True)

print("\n--- Ejecutando operaciones ---")
try:
    realizar_operacion_DAAC(20)
    realizar_operacion_DAAC(1)
    realizar_operacion_DAAC(0)
except ZeroDivisionError:
    print("Capturada división por cero en el programa principal.")

realizar_operacion_DAAC(50)

try:
    realizar_operacion_DAAC("texto")
except Exception:
    print("Capturada excepción inesperada en el programa principal.")

logger_DAAC.info("INFO: Fin de la demostración de logging.")
