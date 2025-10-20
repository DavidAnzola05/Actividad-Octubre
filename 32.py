from abc import ABC, abstractmethod

class Vehiculo_DAAC(ABC):
    @abstractmethod
    def tipo_DAAC(self):
        pass
    @abstractmethod
    def arrancar_DAAC(self):
        pass

class Coche_DAAC(Vehiculo_DAAC):
    def tipo_DAAC(self):
        return "Coche"
    def arrancar_DAAC(self):
        return "El coche ruge y arranca."

class Moto_DAAC(Vehiculo_DAAC):
    def tipo_DAAC(self):
        return "Moto"
    def arrancar_DAAC(self):
        return "La moto se enciende con un bramido."

class Bicicleta_DAAC(Vehiculo_DAAC):
    def tipo_DAAC(self):
        return "Bicicleta"
    def arrancar_DAAC(self):
        return "La bicicleta empieza a rodar con el pedaleo."

class FabricaVehiculos_DAAC(ABC):
    @abstractmethod
    def crear_vehiculo_DAAC(self):
        pass
    def operar_vehiculo_DAAC(self):
        vehiculo_DAAC = self.crear_vehiculo_DAAC()
        resultado_DAAC = f"Creando {vehiculo_DAAC.tipo_DAAC()} y luego... {vehiculo_DAAC.arrancar_DAAC()}"
        return resultado_DAAC

class FabricaCoches_DAAC(FabricaVehiculos_DAAC):
    def crear_vehiculo_DAAC(self):
        return Coche_DAAC()

class FabricaMotos_DAAC(FabricaVehiculos_DAAC):
    def crear_vehiculo_DAAC(self):
        return Moto_DAAC()

class FabricaBicicletas_DAAC(FabricaVehiculos_DAAC):
    def crear_vehiculo_DAAC(self):
        return Bicicleta_DAAC()

def cliente_DAAC(fabrica_DAAC: FabricaVehiculos_DAAC):
    print(f"Cliente: He pedido un vehículo y: {fabrica_DAAC.operar_vehiculo_DAAC()}")

print("--- Demostrando Patrón Factory Method ---")
print("\nSolicitando un coche:")
cliente_DAAC(FabricaCoches_DAAC())
print("\nSolicitando una moto:")
cliente_DAAC(FabricaMotos_DAAC())
print("\nSolicitando una bicicleta:")
cliente_DAAC(FabricaBicicletas_DAAC())
