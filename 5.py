class ProductoDAAC:
    def __init__(self, nombre_DAAC, precio_DAAC, stock_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.precio_DAAC = precio_DAAC
        self.stock_DAAC = stock_DAAC

    def mostrar_informacion_DAAC(self):
        return f"Producto: {self.nombre_DAAC} | Precio: ${self.precio_DAAC} | Stock: {self.stock_DAAC} unidades"

    def actualizar_stock_DAAC(self, cantidad_DAAC):
        self.stock_DAAC += cantidad_DAAC
        return f"Stock actualizado. Nuevo stock: {self.stock_DAAC} unidades"

    def calcular_valor_total_DAAC(self, unidades_DAAC):
        if unidades_DAAC > self.stock_DAAC:
            return "Error: No hay suficiente stock disponible."
        total_DAAC = unidades_DAAC * self.precio_DAAC
        return f"Valor total por {unidades_DAAC} unidades: ${total_DAAC}"

producto_DAAC = ProductoDAAC("Camiseta", 35000, 20)
print(producto_DAAC.mostrar_informacion_DAAC())
print(producto_DAAC.calcular_valor_total_DAAC(5))
print(producto_DAAC.actualizar_stock_DAAC(-5))
print(producto_DAAC.mostrar_informacion_DAAC())
print(producto_DAAC.calcular_valor_total_DAAC(30))
