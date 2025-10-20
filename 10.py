# Este es el archivo n�mero 10
class MascotaDAAC:
    def __init__(self, nombre_DAAC, especie_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.especie_DAAC = especie_DAAC
        self.estado_animo_DAAC = "Feliz"

    def alimentar_DAAC(self):
        self.estado_animo_DAAC = "Satisfecho"
        return f"{self.nombre_DAAC} ha sido alimentado y ahora está {self.estado_animo_DAAC}."

    def jugar_DAAC(self):
        self.estado_animo_DAAC = "Animado"
        return f"{self.nombre_DAAC} ha jugado y ahora está {self.estado_animo_DAAC}."

    def dormir_DAAC(self):
        self.estado_animo_DAAC = "Durmiendo"
        return f"{self.nombre_DAAC} se ha dormido y ahora está {self.estado_animo_DAAC}."

    def mostrar_estado_DAAC(self):
        return f"{self.nombre_DAAC}, tu {self.especie_DAAC}, está {self.estado_animo_DAAC}."

mascota1_DAAC = MascotaDAAC("Max", "Perro")
print(mascota1_DAAC.mostrar_estado_DAAC())
print(mascota1_DAAC.alimentar_DAAC())
print(mascota1_DAAC.mostrar_estado_DAAC())
print(mascota1_DAAC.jugar_DAAC())
print(mascota1_DAAC.mostrar_estado_DAAC())
print(mascota1_DAAC.dormir_DAAC())
print(mascota1_DAAC.mostrar_estado_DAAC())
print(mascota1_DAAC.alimentar_DAAC())

mascota2_DAAC = MascotaDAAC("Luna", "Gato")
print(mascota2_DAAC.mostrar_estado_DAAC())
print(mascota2_DAAC.jugar_DAAC())
print(mascota2_DAAC.dormir_DAAC())
print(mascota2_DAAC.mostrar_estado_DAAC())
