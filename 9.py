class RectanguloDAAC:
    def __init__(self, largo_DAAC, ancho_DAAC):
        if largo_DAAC > 0 and ancho_DAAC > 0:
            self.largo_DAAC = largo_DAAC
            self.ancho_DAAC = ancho_DAAC
        else:
            raise ValueError("El largo y el ancho deben ser valores positivos.")

    def calcular_area_DAAC(self):
        return self.largo_DAAC * self.ancho_DAAC

    def calcular_perimetro_DAAC(self):
        return 2 * (self.largo_DAAC + self.ancho_DAAC)

    def mostrar_dimensiones_DAAC(self):
        return f"Rectángulo con Largo: {self.largo_DAAC} unidades, Ancho: {self.ancho_DAAC} unidades."

try:
    rectangulo1_DAAC = RectanguloDAAC(10, 5)
    print(rectangulo1_DAAC.mostrar_dimensiones_DAAC())
    print(f"Área: {rectangulo1_DAAC.calcular_area_DAAC()} unidades cuadradas.")
    print(f"Perímetro: {rectangulo1_DAAC.calcular_perimetro_DAAC()} unidades.")

    rectangulo2_DAAC = RectanguloDAAC(7.5, 3)
    print(rectangulo2_DAAC.mostrar_dimensiones_DAAC())
    print(f"Área: {rectangulo2_DAAC.calcular_area_DAAC()} unidades cuadradas.")
    print(f"Perímetro: {rectangulo2_DAAC.calcular_perimetro_DAAC()} unidades.")

    rectangulo_invalido_DAAC = RectanguloDAAC(-5, 2)

except ValueError as e:
    print(f"Error al crear rectángulo: {e}")
