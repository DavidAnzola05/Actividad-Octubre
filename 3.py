class CuentaBancariaDAAC:
    def __init__(self, saldo_inicial_DAAC):
        self.saldo_DAAC = saldo_inicial_DAAC

    def depositar_DAAC(self, monto_DAAC):
        self.saldo_DAAC += monto_DAAC
        return f"Depósito exitoso. Nuevo saldo: ${self.saldo_DAAC}"

    def retirar_DAAC(self, monto_DAAC):
        if monto_DAAC > self.saldo_DAAC:
            return "Error: Saldo insuficiente."
        self.saldo_DAAC -= monto_DAAC
        return f"Retiro exitoso. Nuevo saldo: ${self.saldo_DAAC}"

    def mostrar_saldo_DAAC(self):
        return f"Saldo actual: ${self.saldo_DAAC}"

cuenta_DAAC = CuentaBancariaDAAC(1000)
print(cuenta_DAAC.mostrar_saldo_DAAC())
print(cuenta_DAAC.depositar_DAAC(500))
print(cuenta_DAAC.retirar_DAAC(200))
print(cuenta_DAAC.retirar_DAAC(2000))
print(cuenta_DAAC.mostrar_saldo_DAAC())
