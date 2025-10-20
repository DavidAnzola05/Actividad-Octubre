from abc import ABC, abstractmethod

class EstrategiaPago_DAAC(ABC):
    @abstractmethod
    def pagar_DAAC(self, monto_DAAC):
        pass

class PagoTarjetaCredito_DAAC(EstrategiaPago_DAAC):
    def __init__(self, numero_tarjeta_DAAC, fecha_exp_DAAC, cvv_DAAC):
        self.numero_tarjeta_DAAC = numero_tarjeta_DAAC
        self.fecha_exp_DAAC = fecha_exp_DAAC
        self.cvv_DAAC = cvv_DAAC
    def pagar_DAAC(self, monto_DAAC):
        print(f"Pagando {monto_DAAC:.2f}€ con Tarjeta de Crédito (**** {self.numero_tarjeta_DAAC[-4:]}).")
        return True

class PagoPayPal_DAAC(EstrategiaPago_DAAC):
    def __init__(self, email_DAAC):
        self.email_DAAC = email_DAAC
    def pagar_DAAC(self, monto_DAAC):
        print(f"Pagando {monto_DAAC:.2f}€ con PayPal (cuenta: {self.email_DAAC}).")
        return True

class PagoTransferenciaBancaria_DAAC(EstrategiaPago_DAAC):
    def __init__(self, banco_DAAC, cuenta_DAAC):
        self.banco_DAAC = banco_DAAC
        self.cuenta_DAAC = cuenta_DAAC
    def pagar_DAAC(self, monto_DAAC):
        print(f"Pagando {monto_DAAC:.2f}€ con Transferencia Bancaria (Banco: {self.banco_DAAC}, Cuenta: {self.cuenta_DAAC}).")
        return True

class CarritoCompras_DAAC:
    def __init__(self):
        self.productos_DAAC = []
        self._estrategia_pago_DAAC = None
    def agregar_producto_DAAC(self, nombre_DAAC, precio_DAAC):
        self.productos_DAAC.append({"nombre": nombre_DAAC, "precio": precio_DAAC})
        print(f"'{nombre_DAAC}' agregado al carrito.")
    def establecer_estrategia_pago_DAAC(self, estrategia_DAAC: EstrategiaPago_DAAC):
        self._estrategia_pago_DAAC = estrategia_DAAC
        print(f"Estrategia de pago establecida: {type(estrategia_DAAC).__name__}.")
    def checkout_DAAC(self):
        if not self.productos_DAAC:
            print("El carrito está vacío.")
            return False
        if not self._estrategia_pago_DAAC:
            print("No se ha seleccionado una estrategia de pago.")
            return False
        monto_total_DAAC = sum(item["precio"] for item in self.productos_DAAC)
        print(f"\nProcesando pago de {monto_total_DAAC:.2f}€...")
        if self._estrategia_pago_DAAC.pagar_DAAC(monto_total_DAAC):
            print("Pago completado exitosamente.")
            self.productos_DAAC = []
            return True
        else:
            print("El pago ha fallado.")
            return False

print("--- Demostrando Patrón Strategy (DAAC) ---")
mi_carrito_DAAC = CarritoCompras_DAAC()
mi_carrito_DAAC.agregar_producto_DAAC("Laptop", 1200.00)
mi_carrito_DAAC.agregar_producto_DAAC("Ratón Gaming", 50.00)

print("\nIntentando pagar con Tarjeta de Crédito:")
tarjeta_DAAC = PagoTarjetaCredito_DAAC("1234-5678-9012-3456", "12/25", "123")
mi_carrito_DAAC.establecer_estrategia_pago_DAAC(tarjeta_DAAC)
mi_carrito_DAAC.checkout_DAAC()

mi_carrito_DAAC.agregar_producto_DAAC("Teclado Mecánico", 150.00)
print("\nIntentando pagar con PayPal:")
paypal_DAAC = PagoPayPal_DAAC("usuario@ejemplo.com")
mi_carrito_DAAC.establecer_estrategia_pago_DAAC(paypal_DAAC)
mi_carrito_DAAC.checkout_DAAC()

mi_carrito_DAAC.agregar_producto_DAAC("Monitor 4K", 400.00)
mi_carrito_DAAC.establecer_estrategia_pago_DAAC(PagoTransferenciaBancaria_DAAC("BBVA", "ES12345678901234567890"))
mi_carrito_DAAC.checkout_DAAC()
