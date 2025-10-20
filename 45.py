print("--- Demostración de Closures y Funciones de Orden Superior DAAC ---")

def aplicar_operacion_DAAC(operacion):
    def ejecutar_operacion_DAAC(a, b):
        return operacion(a, b)
    return ejecutar_operacion_DAAC

def sumar_DAAC(x, y):
    return x + y

sumador_DAAC = aplicar_operacion_DAAC(sumar_DAAC)
print(f"Usando sumador_DAAC(10, 5): {sumador_DAAC(10, 5)}")

def multiplicar_DAAC(x, y):
    return x * y

multiplicador_DAAC = aplicar_operacion_DAAC(multiplicar_DAAC)
print(f"Usando multiplicador_DAAC(10, 5): {multiplicador_DAAC(10, 5)}")

print("\n--- Demostración de Closures DAAC ---")

def crear_saludador_DAAC(prefijo_saludo_DAAC):
    def saludar_DAAC(nombre_DAAC):
        return f"{prefijo_saludo_DAAC}, {nombre_DAAC}!"
    return saludar_DAAC

saludar_hola_DAAC = crear_saludador_DAAC("Hola")
print(f"Usando saludar_hola_DAAC('Alice'): {saludar_hola_DAAC('Alice')}")

saludar_que_tal_DAAC = crear_saludador_DAAC("¿Qué tal")
print(f"Usando saludar_que_tal_DAAC('Bob'): {saludar_que_tal_DAAC('Bob')}")

def crear_contador_DAAC():
    conteo_DAAC = 0
    def incrementar_DAAC():
        nonlocal conteo_DAAC
        conteo_DAAC += 1
        return conteo_DAAC
    return incrementar_DAAC

contador1_DAAC = crear_contador_DAAC()
contador2_DAAC = crear_contador_DAAC()

print(f"Contador 1 DAAC: {contador1_DAAC()}")
print(f"Contador 1 DAAC: {contador1_DAAC()}")
print(f"Contador 2 DAAC: {contador2_DAAC()}")
print(f"Contador 1 DAAC: {contador1_DAAC()}")
print(f"Contador 2 DAAC: {contador2_DAAC()}")

print("--- Fin de la demostración de Closures y Funciones de Orden Superior DAAC ---")
