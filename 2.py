class CalculadoraDAAC:
    def sumar_DAAC(self, a_DAAC, b_DAAC):
        return a_DAAC + b_DAAC

    def restar_DAAC(self, a_DAAC, b_DAAC):
        return a_DAAC - b_DAAC

    def multiplicar_DAAC(self, a_DAAC, b_DAAC):
        return a_DAAC * b_DAAC

    def dividir_DAAC(self, a_DAAC, b_DAAC):
        if b_DAAC == 0:
            return "Error: No se puede dividir entre cero."
        return a_DAAC / b_DAAC

calculadora_DAAC = CalculadoraDAAC()
print("Suma:", calculadora_DAAC.sumar_DAAC(10, 5))
print("Resta:", calculadora_DAAC.restar_DAAC(10, 5))
print("Multiplicación:", calculadora_DAAC.multiplicar_DAAC(10, 5))
print("División:", calculadora_DAAC.dividir_DAAC(10, 5))
print("División entre cero:", calculadora_DAAC.dividir_DAAC(10, 0))
