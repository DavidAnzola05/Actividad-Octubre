from functools import reduce

print("--- Demostración de Funciones Lambda en Python (DAAC) ---")

suma_DAAC = lambda a_DAAC, b_DAAC: a_DAAC + b_DAAC
print(f"Suma de 5 y 3: {suma_DAAC(5, 3)}")

numeros_DAAC = [1, 2, 3, 4, 5]
cuadrados_DAAC = list(map(lambda x_DAAC: x_DAAC * x_DAAC, numeros_DAAC))
print(f"Cuadrados de {numeros_DAAC}: {cuadrados_DAAC}")

numeros_pares_DAAC = list(filter(lambda x_DAAC: x_DAAC % 2 == 0, numeros_DAAC))
print(f"Números pares de {numeros_DAAC}: {numeros_pares_DAAC}")

personas_DAAC = [
    {'nombre': 'Alice', 'edad': 30},
    {'nombre': 'Bob', 'edad': 25},
    {'nombre': 'Charlie', 'edad': 35}
]
personas_ordenadas_por_edad_DAAC = sorted(personas_DAAC, key=lambda p_DAAC: p_DAAC['edad'])
print(f"Personas ordenadas por edad: {personas_ordenadas_por_edad_DAAC}")

producto_total_DAAC = reduce(lambda acum_DAAC, elem_DAAC: acum_DAAC * elem_DAAC, numeros_DAAC)
print(f"Producto de todos los números en {numeros_DAAC}: {producto_total_DAAC}")

print("--- Fin de la demostración de Funciones Lambda (DAAC) ---")
