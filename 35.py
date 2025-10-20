from abc import ABC, abstractmethod

class Cafe_DAAC(ABC):
    @abstractmethod
    def obtener_costo_DAAC(self):
        pass
    @abstractmethod
    def obtener_descripcion_DAAC(self):
        pass

class CafeSimple_DAAC(Cafe_DAAC):
    def obtener_costo_DAAC(self):
        return 2.0
    def obtener_descripcion_DAAC(self):
        return "Café simple"

class DecoradorCafe_DAAC(Cafe_DAAC, ABC):
    def __init__(self, cafe_DAAC: Cafe_DAAC):
        self._cafe_DAAC = cafe_DAAC
    @abstractmethod
    def obtener_costo_DAAC(self):
        pass
    @abstractmethod
    def obtener_descripcion_DAAC(self):
        pass

class Leche_DAAC(DecoradorCafe_DAAC):
    def __init__(self, cafe_DAAC: Cafe_DAAC):
        super().__init__(cafe_DAAC)
    def obtener_costo_DAAC(self):
        return self._cafe_DAAC.obtener_costo_DAAC() + 0.5
    def obtener_descripcion_DAAC(self):
        return self._cafe_DAAC.obtener_descripcion_DAAC() + ", con leche"

class Azucar_DAAC(DecoradorCafe_DAAC):
    def __init__(self, cafe_DAAC: Cafe_DAAC):
        super().__init__(cafe_DAAC)
    def obtener_costo_DAAC(self):
        return self._cafe_DAAC.obtener_costo_DAAC() + 0.2
    def obtener_descripcion_DAAC(self):
        return self._cafe_DAAC.obtener_descripcion_DAAC() + ", con azúcar"

class Caramelo_DAAC(DecoradorCafe_DAAC):
    def __init__(self, cafe_DAAC: Cafe_DAAC):
        super().__init__(cafe_DAAC)
    def obtener_costo_DAAC(self):
        return self._cafe_DAAC.obtener_costo_DAAC() + 1.0
    def obtener_descripcion_DAAC(self):
        return self._cafe_DAAC.obtener_descripcion_DAAC() + ", con caramelo"

print("--- Demostrando Patrón Decorator (DAAC) ---")

cafe1_DAAC = CafeSimple_DAAC()
print(f"Pedido 1: {cafe1_DAAC.obtener_descripcion_DAAC()} - Costo: {cafe1_DAAC.obtener_costo_DAAC():.2f}€")

cafe2_DAAC = Leche_DAAC(CafeSimple_DAAC())
print(f"Pedido 2: {cafe2_DAAC.obtener_descripcion_DAAC()} - Costo: {cafe2_DAAC.obtener_costo_DAAC():.2f}€")

cafe3_DAAC = Azucar_DAAC(Leche_DAAC(CafeSimple_DAAC()))
print(f"Pedido 3: {cafe3_DAAC.obtener_descripcion_DAAC()} - Costo: {cafe3_DAAC.obtener_costo_DAAC():.2f}€")

cafe4_DAAC = Caramelo_DAAC(Azucar_DAAC(Leche_DAAC(CafeSimple_DAAC())))
print(f"Pedido 4: {cafe4_DAAC.obtener_descripcion_DAAC()} - Costo: {cafe4_DAAC.obtener_costo_DAAC():.2f}€")

cafe5_DAAC = Caramelo_DAAC(CafeSimple_DAAC())
print(f"Pedido 5: {cafe5_DAAC.obtener_descripcion_DAAC()} - Costo: {cafe5_DAAC.obtener_costo_DAAC():.2f}€")
