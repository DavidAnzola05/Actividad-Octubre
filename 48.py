import json
import pickle

print("--- Serialización con JSON DAAC ---")

datos_json_DAAC = {
    'nombre_DAAC': 'Juan DAAC',
    'edad_DAAC': 30,
    'ciudades_DAAC': ['Madrid', 'Barcelona'],
    'activo_DAAC': True
}

cadena_json_DAAC = json.dumps(datos_json_DAAC, indent=4)
print("Objeto DAAC serializado a cadena JSON:\n", cadena_json_DAAC)

with open('datos_DAAC.json', 'w') as f_DAAC:
    json.dump(datos_json_DAAC, f_DAAC, indent=4)
print("\nObjeto DAAC guardado en 'datos_DAAC.json'.")

objeto_deserializado_json_DAAC = json.loads(cadena_json_DAAC)
print("Cadena JSON DAAC deserializada a objeto Python:", objeto_deserializado_json_DAAC)

with open('datos_DAAC.json', 'r') as f_DAAC:
    objeto_desde_archivo_json_DAAC = json.load(f_DAAC)
print("Objeto DAAC cargado desde 'datos_DAAC.json':", objeto_desde_archivo_json_DAAC)


print("\n--- Serialización con Pickle DAAC ---")

class Persona_DAAC:
    def __init__(self, nombre_DAAC, edad_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.edad_DAAC = edad_DAAC

    def __repr__(self):
        return f"Persona_DAAC('{self.nombre_DAAC}', {self.edad_DAAC})"

personas_pickle_DAAC = [Persona_DAAC('Ana DAAC', 25), Persona_DAAC('Carlos DAAC', 40)]

bytes_pickle_DAAC = pickle.dumps(personas_pickle_DAAC)
print("Objeto DAAC serializado a bytes con Pickle:", bytes_pickle_DAAC)

with open('datos_DAAC.pkl', 'wb') as f_DAAC:
    pickle.dump(personas_pickle_DAAC, f_DAAC)
print("\nObjeto DAAC guardado en 'datos_DAAC.pkl'.")

objeto_deserializado_pickle_DAAC = pickle.loads(bytes_pickle_DAAC)
print("Bytes Pickle DAAC deserializados a objeto Python:", objeto_deserializado_pickle_DAAC)

with open('datos_DAAC.pkl', 'rb') as f_DAAC:
    objeto_desde_archivo_pickle_DAAC = pickle.load(f_DAAC)
print("Objeto DAAC cargado desde 'datos_DAAC.pkl':", objeto_desde_archivo_pickle_DAAC)
