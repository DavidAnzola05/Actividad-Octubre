from abc import ABC, abstractmethod
import json
import os

class ArchivoDAVIDALEJANDROANZOLACAICEDO(ABC):
    def __init__(self, rutaDAVIDALEJANDROANZOLACAICEDO):
        if not isinstance(rutaDAVIDALEJANDROANZOLACAICEDO, str) or not rutaDAVIDALEJANDROANZOLACAICEDO.strip():
            raise ValueError("La ruta del archivo no puede estar vacía.")
        self.rutaDAVIDALEJANDROANZOLACAICEDO = rutaDAVIDALEJANDROANZOLACAICEDO
        self.contenidoDAVIDALEJANDROANZOLACAICEDO = None

    @abstractmethod
    def leerDAVIDALEJANDROANZOLACAICEDO(self):
        pass

    @abstractmethod
    def escribirDAVIDALEJANDROANZOLACAICEDO(self, datosDAVIDALEJANDROANZOLACAICEDO):
        pass

    def cerrarDAVIDALEJANDROANZOLACAICEDO(self):
        print(f"Archivo '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' cerrado.")


class ArchivoTextoDAVIDALEJANDROANZOLACAICEDO(ArchivoDAVIDALEJANDROANZOLACAICEDO):
    def __init__(self, rutaDAVIDALEJANDROANZOLACAICEDO):
        super().__init__(rutaDAVIDALEJANDROANZOLACAICEDO)

    def leerDAVIDALEJANDROANZOLACAICEDO(self):
        try:
            with open(self.rutaDAVIDALEJANDROANZOLACAICEDO, 'r', encoding='utf-8') as f:
                self.contenidoDAVIDALEJANDROANZOLACAICEDO = f.read()
                print(f"Contenido de '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' leído exitosamente (Texto).")
                return self.contenidoDAVIDALEJANDROANZOLACAICEDO
        except FileNotFoundError:
            print(f"Error: El archivo '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' no fue encontrado.")
            return None
        except Exception as e:
            print(f"Error al leer archivo de texto: {e}")
            return None

    def escribirDAVIDALEJANDROANZOLACAICEDO(self, datosDAVIDALEJANDROANZOLACAICEDO):
        if not isinstance(datosDAVIDALEJANDROANZOLACAICEDO, str):
            raise TypeError("Los datos para ArchivoTexto deben ser una cadena de texto.")
        try:
            with open(self.rutaDAVIDALEJANDROANZOLACAICEDO, 'w', encoding='utf-8') as f:
                f.write(datosDAVIDALEJANDROANZOLACAICEDO)
                print(f"Datos escritos exitosamente en '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' (Texto).")
        except Exception as e:
            print(f"Error al escribir archivo de texto: {e}")


class ArchivoJSONDAVIDALEJANDROANZOLACAICEDO(ArchivoDAVIDALEJANDROANZOLACAICEDO):
    def __init__(self, rutaDAVIDALEJANDROANZOLACAICEDO):
        super().__init__(rutaDAVIDALEJANDROANZOLACAICEDO)

    def leerDAVIDALEJANDROANZOLACAICEDO(self):
        try:
            with open(self.rutaDAVIDALEJANDROANZOLACAICEDO, 'r', encoding='utf-8') as f:
                self.contenidoDAVIDALEJANDROANZOLACAICEDO = json.load(f)
                print(f"Contenido de '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' leído exitosamente (JSON).")
                return self.contenidoDAVIDALEJANDROANZOLACAICEDO
        except FileNotFoundError:
            print(f"Error: El archivo '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' no fue encontrado.")
            return None
        except json.JSONDecodeError:
            print(f"Error: El archivo '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' no es un JSON válido.")
            return None
        except Exception as e:
            print(f"Error al leer archivo JSON: {e}")
            return None

    def escribirDAVIDALEJANDROANZOLACAICEDO(self, datosDAVIDALEJANDROANZOLACAICEDO):
        if not isinstance(datosDAVIDALEJANDROANZOLACAICEDO, (dict, list)):
            raise TypeError("Los datos para ArchivoJSON deben ser un diccionario o una lista.")
        try:
            with open(self.rutaDAVIDALEJANDROANZOLACAICEDO, 'w', encoding='utf-8') as f:
                json.dump(datosDAVIDALEJANDROANZOLACAICEDO, f, indent=4, ensure_ascii=False)
                print(f"Datos escritos exitosamente en '{self.rutaDAVIDALEJANDROANZOLACAICEDO}' (JSON).")
        except Exception as e:
            print(f"Error al escribir archivo JSON: {e}")


def procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivoDAVIDALEJANDROANZOLACAICEDO, operacionDAVIDALEJANDROANZOLACAICEDO, datosDAVIDALEJANDROANZOLACAICEDO=None):
    if operacionDAVIDALEJANDROANZOLACAICEDO == "escribir":
        archivoDAVIDALEJANDROANZOLACAICEDO.escribirDAVIDALEJANDROANZOLACAICEDO(datosDAVIDALEJANDROANZOLACAICEDO)
    elif operacionDAVIDALEJANDROANZOLACAICEDO == "leer":
        contenidoDAVIDALEJANDROANZOLACAICEDO = archivoDAVIDALEJANDROANZOLACAICEDO.leerDAVIDALEJANDROANZOLACAICEDO()
        if contenidoDAVIDALEJANDROANZOLACAICEDO is not None:
            print(f"Contenido leído:\n{contenidoDAVIDALEJANDROANZOLACAICEDO}")
    archivoDAVIDALEJANDROANZOLACAICEDO.cerrarDAVIDALEJANDROANZOLACAICEDO()


ruta_textoDAVIDALEJANDROANZOLACAICEDO = "datos.txt"
ruta_jsonDAVIDALEJANDROANZOLACAICEDO = "config.json"

archivo_textoDAVIDALEJANDROANZOLACAICEDO = ArchivoTextoDAVIDALEJANDROANZOLACAICEDO(ruta_textoDAVIDALEJANDROANZOLACAICEDO)
archivo_jsonDAVIDALEJANDROANZOLACAICEDO = ArchivoJSONDAVIDALEJANDROANZOLACAICEDO(ruta_jsonDAVIDALEJANDROANZOLACAICEDO)

print("\n--- Manejo de Archivo de Texto ---")
procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivo_textoDAVIDALEJANDROANZOLACAICEDO, "escribir", "Hola, este es un mensaje de prueba para el archivo de texto.\n¡Saludos!")
procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivo_textoDAVIDALEJANDROANZOLACAICEDO, "leer")

print("\n--- Manejo de Archivo JSON ---")
datos_configDAVIDALEJANDROANZOLACAICEDO = {"nombre": "AppGamma", "version": "1.0", "configuracion": {"tema": "oscuro", "idioma": "es"}}
procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivo_jsonDAVIDALEJANDROANZOLACAICEDO, "escribir", datos_configDAVIDALEJANDROANZOLACAICEDO)
procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivo_jsonDAVIDALEJANDROANZOLACAICEDO, "leer")

print("\n--- Prueba de errores ---")
try:
    procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivo_textoDAVIDALEJANDROANZOLACAICEDO, "escribir", {"clave": "valor"})
except TypeError as e:
    print(f"Error esperado: {e}")
try:
    procesar_archivoDAVIDALEJANDROANZOLACAICEDO(archivo_jsonDAVIDALEJANDROANZOLACAICEDO, "escribir", "Esto no es un JSON")
except TypeError as e:
    print(f"Error esperado: {e}")

if os.path.exists(ruta_textoDAVIDALEJANDROANZOLACAICEDO):
    os.remove(ruta_textoDAVIDALEJANDROANZOLACAICEDO)
    print(f"\nArchivo '{ruta_textoDAVIDALEJANDROANZOLACAICEDO}' eliminado.")
if os.path.exists(ruta_jsonDAVIDALEJANDROANZOLACAICEDO):
    os.remove(ruta_jsonDAVIDALEJANDROANZOLACAICEDO)
    print(f"Archivo '{ruta_jsonDAVIDALEJANDROANZOLACAICEDO}' eliminado.")
