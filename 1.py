class PersonaDAAC:
    def __init__(self, nombre_DAAC, edad_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.edad_DAAC = edad_DAAC

    def saludar_DAAC(self):
        return f"Hola, mi nombre es {self.nombre_DAAC}."

    def cumplir_anios_DAAC(self):
        self.edad_DAAC += 1
        return f"¡Feliz cumpleaños, {self.nombre_DAAC}! Ahora tienes {self.edad_DAAC} años."

persona1_DAAC = PersonaDAAC("Ana", 30)
print(persona1_DAAC.saludar_DAAC())
print(persona1_DAAC.cumplir_anios_DAAC())
print(persona1_DAAC.saludar_DAAC())

persona2_DAAC = PersonaDAAC("Carlos", 25)
print(persona2_DAAC.saludar_DAAC())
