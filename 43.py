print("--- Generadores y Yield con DAVID ALEJANDRO ANZOLA CAICEDO ---")

def generador_numeros_DAAC(n):
    print("Iniciando generador_numeros_DAAC...")
    i = 0
    while i < n:
        yield i
        i += 1
    print("Generador_numeros_DAAC finalizado.")

mi_generador_DAAC = generador_numeros_DAAC(5)
print("Objeto generador creado:", mi_generador_DAAC)
for num_DAAC in mi_generador_DAAC:
    print(f"Obtenido: {num_DAAC}")

print("\n--- Generador para números pares DAAC ---")

def generador_pares_DAAC(limite):
    print("Iniciando generador_pares_DAAC...")
    num = 0
    while num <= limite:
        if num % 2 == 0:
            yield num
        num += 1
    print("Generador_pares_DAAC finalizado.")

for par_DAAC in generador_pares_DAAC(10):
    print(f"Par: {par_DAAC}")

print("\n--- Generador para procesar archivo simulado DAAC ---")

def leer_archivo_linea_por_linea_DAAC(nombre_archivo):
    print(f"Abriendo archivo simulado: {nombre_archivo}")
    lineas_simuladas_DAAC = [
        "Esta es la linea 1.",
        "La linea 2 contiene algo mas.",
        "Finalmente, la linea 3."
    ]
    for i, linea in enumerate(lineas_simuladas_DAAC):
        yield f"({i+1}) {linea.strip()}"
    print(f"Cerrando archivo simulado: {nombre_archivo}")

for linea_DAAC in leer_archivo_linea_por_linea_DAAC("datos_grandes_DAAC.txt"):
    print(f"Procesando: {linea_DAAC}")

print("--- Fin de Generadores y Yield con DAVID ALEJANDRO ANZOLA CAICEDO ---")
