class VehiculoDAAC:
    def __init__(self, marca_DAAC, modelo_DAAC):
        self.marca_DAAC = marca_DAAC
        self.modelo_DAAC = modelo_DAAC
        self.velocidad_DAAC = 0

    def acelerar_DAAC(self, incremento_DAAC):
        self.velocidad_DAAC += incremento_DAAC
        return f"El vehículo {self.marca_DAAC} {self.modelo_DAAC} acelera a {self.velocidad_DAAC} km/h."

    def frenar_DAAC(self, decremento_DAAC):
        if self.velocidad_DAAC - decremento_DAAC < 0:
            self.velocidad_DAAC = 0
        else:
            self.velocidad_DAAC -= decremento_DAAC
        return f"El vehículo {self.marca_DAAC} {self.modelo_DAAC} frena a {self.velocidad_DAAC} km/h."

    def mostrar_velocidad_DAAC(self):
        return f"Velocidad actual: {self.velocidad_DAAC} km/h."

vehiculo_DAAC = VehiculoDAAC("Toyota", "Corolla")
print(vehiculo_DAAC.mostrar_velocidad_DAAC())
print(vehiculo_DAAC.acelerar_DAAC(50))
print(vehiculo_DAAC.acelerar_DAAC(30))
print(vehiculo_DAAC.frenar_DAAC(60))
print(vehiculo_DAAC.frenar_DAAC(30))
print(vehiculo_DAAC.mostrar_velocidad_DAAC())
