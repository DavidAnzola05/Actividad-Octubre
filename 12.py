class VehiculoDAAC:
    def __init__(self, marca_DAAC, modelo_DAAC):
        self.marca_DAAC = marca_DAAC  # Atributo común a todos los vehículos
        self.modelo_DAAC = modelo_DAAC  # Atributo común a todos los vehículos
        self.velocidad_DAAC = 0  # Velocidad inicial

    def acelerar_DAAC(self, incremento_DAAC):
        self.velocidad_DAAC += incremento_DAAC
        return f"{self.marca_DAAC} {self.modelo_DAAC} acelera a {self.velocidad_DAAC} km/h."

    def frenar_DAAC(self, decremento_DAAC):
        self.velocidad_DAAC = max(0, self.velocidad_DAAC - decremento_DAAC)  # La velocidad no puede ser negativa
        return f"{self.marca_DAAC} {self.modelo_DAAC} frena a {self.velocidad_DAAC} km/h."

    def mostrar_info_DAAC(self):
        return f"Vehículo: {self.marca_DAAC} {self.modelo_DAAC}, Velocidad actual: {self.velocidad_DAAC} km/h."


class AutoDAAC(VehiculoDAAC):  # Auto hereda de Vehiculo
    def __init__(self, marca_DAAC, modelo_DAAC, num_puertas_DAAC):
        super().__init__(marca_DAAC, modelo_DAAC)  # Llama al constructor de la clase base
        self.num_puertas_DAAC = num_puertas_DAAC  # Atributo específico de Auto

    def abrir_puertas_DAAC(self):
        return f"El {self.marca_DAAC} {self.modelo_DAAC} abre sus {self.num_puertas_DAAC} puertas."

    def acelerar_DAAC(self, incremento_DAAC):  # Sobrescribe el método acelerar
        self.velocidad_DAAC += incremento_DAAC * 1.2  # Los autos aceleran un poco más rápido
        return f"El Auto {self.marca_DAAC} {self.modelo_DAAC} rugió y aceleró a {self.velocidad_DAAC} km/h."


class MotoDAAC(VehiculoDAAC):  # Moto hereda de Vehiculo
    def __init__(self, marca_DAAC, modelo_DAAC, tipo_manillar_DAAC):
        super().__init__(marca_DAAC, modelo_DAAC)  # Llama al constructor de la clase base
        self.tipo_manillar_DAAC = tipo_manillar_DAAC  # Atributo específico de Moto

    def hacer_caballito_DAAC(self):
        return f"La Moto {self.marca_DAAC} {self.modelo_DAAC} está haciendo un caballito!"

    def acelerar_DAAC(self, incremento_DAAC):  # Sobrescribe el método acelerar
        self.velocidad_DAAC += incremento_DAAC * 1.5  # Las motos aceleran aún más rápido
        return f"La Moto {self.marca_DAAC} {self.modelo_DAAC} se lanzó a {self.velocidad_DAAC} km/h."


# Uso de las clases
vehiculo_generico_DAAC = VehiculoDAAC("Genérica", "ModeloX")
print(vehiculo_generico_DAAC.mostrar_info_DAAC())
print(vehiculo_generico_DAAC.acelerar_DAAC(20))
print(vehiculo_generico_DAAC.frenar_DAAC(10))

auto1_DAAC = AutoDAAC("Toyota", "Corolla", 4)
print(auto1_DAAC.mostrar_info_DAAC())
print(auto1_DAAC.abrir_puertas_DAAC())
print(auto1_DAAC.acelerar_DAAC(30))  # Utiliza el acelerar modificado del Auto
print(auto1_DAAC.frenar_DAAC(15))

moto1_DAAC = MotoDAAC("Honda", "CBR500R", "Deportivo")
print(moto1_DAAC.mostrar_info_DAAC())
print(moto1_DAAC.hacer_caballito_DAAC())
print(moto1_DAAC.acelerar_DAAC(40))  # Utiliza el acelerar modificado de la Moto
print(moto1_DAAC.frenar_DAAC(20))
print(moto1_DAAC.mostrar_info_DAAC())