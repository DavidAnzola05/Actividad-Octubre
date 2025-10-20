import functools
import logging

logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

def manejar_errores_DAAC(retorno_defecto_DAAC=None):
    def decorador_DAAC(funcion_DAAC):
        @functools.wraps(funcion_DAAC)
        def envoltura_DAAC(*args, **kwargs):
            try:
                return funcion_DAAC(*args, **kwargs)
            except Exception as e_DAAC:
                logging.error(f"Error en la función '{funcion_DAAC.__name__}': {e_DAAC}", exc_info=True)
                return retorno_defecto_DAAC
        return envoltura_DAAC
    return decorador_DAAC

@manejar_errores_DAAC(retorno_defecto_DAAC="Error al procesar los datos")
def procesar_datos_DAAC(datos_DAAC):
    if not datos_DAAC:
        raise ValueError("Los datos no pueden estar vacíos")
    if len(datos_DAAC) > 5:
        raise IndexError("Demasiados datos para procesar")
    return f"Datos procesados: {datos_DAAC}"

@manejar_errores_DAAC(retorno_defecto_DAAC=0)
def dividir_DAAC(a_DAAC, b_DAAC):
    return a_DAAC / b_DAAC

@manejar_errores_DAAC()
def conectar_servicio_DAAC(url_DAAC):
    if "error" in url_DAAC:
        raise ConnectionError(f"Fallo al conectar a {url_DAAC}")
    return f"Conectado exitosamente a {url_DAAC}"

print("--- Demostrando Decoradores de Manejo de Errores ---")
resultado1_DAAC = procesar_datos_DAAC([])
print(f"Resultado 1: {resultado1_DAAC}")
resultado2_DAAC = procesar_datos_DAAC([1, 2, 3, 4, 5, 6])
print(f"Resultado 2: {resultado2_DAAC}")
resultado3_DAAC = dividir_DAAC(10, 0)
print(f"Resultado 3: {resultado3_DAAC}")
resultado4_DAAC = procesar_datos_DAAC([1, 2, 3])
print(f"Resultado 4: {resultado4_DAAC}")
resultado5_DAAC = conectar_servicio_DAAC("http://servicio_con_error.com")
print(f"Resultado 5: {resultado5_DAAC}")
resultado6_DAAC = conectar_servicio_DAAC("http://servicio_ok.com")
print(f"Resultado 6: {resultado6_DAAC}")
