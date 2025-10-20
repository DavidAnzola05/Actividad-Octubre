from functools import reduce

print("--- Demostración de Map, Filter y Reduce con DAVID ALEJANDRO ANZOLA CAICEDO ---")

productos_DAAC = [
    {'nombre': 'Laptop', 'precio': 1200, 'cantidad': 5},
    {'nombre': 'Mouse', 'precio': 25, 'cantidad': 20},
    {'nombre': 'Teclado', 'precio': 75, 'cantidad': 10},
    {'nombre': 'Monitor', 'precio': 300, 'cantidad': 3},
    {'nombre': 'Webcam', 'precio': 50, 'cantidad': 15}
]

nombres_mayusculas_DAAC = list(map(lambda p: p['nombre'].upper(), productos_DAAC))
print(f"Nombres de productos en mayúsculas: {nombres_mayusculas_DAAC}")

valores_totales_por_producto_DAAC = list(map(lambda p: p['precio'] * p['cantidad'], productos_DAAC))
print(f"Valores totales por producto: {valores_totales_por_producto_DAAC}")

productos_caros_DAAC = list(filter(lambda p: p['precio'] > 100, productos_DAAC))
print(f"Productos caros (precio > 100): {productos_caros_DAAC}")

productos_en_stock_DAAC = list(filter(lambda p: p['cantidad'] > 10, productos_DAAC))
print(f"Productos con más de 10 unidades en stock: {productos_en_stock_DAAC}")

valor_total_inventario_DAAC = reduce(lambda total, p: total + (p['precio'] * p['cantidad']), productos_DAAC, 0)
print(f"Valor total del inventario: ${valor_total_inventario_DAAC}")

producto_mas_barato_DAAC = reduce(lambda p1, p2: p1 if p1['precio'] < p2['precio'] else p2, productos_DAAC)
print(f"Producto más barato: {producto_mas_barato_DAAC}")

print("--- Fin de la demostración de Map, Filter y Reduce con DAVID ALEJANDRO ANZOLA CAICEDO ---")
