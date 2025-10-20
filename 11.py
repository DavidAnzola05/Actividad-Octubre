class AnimalDAAC:
    def __init__(self, nombre_DAAC):
        self.nombre_DAAC = nombre_DAAC  # Atributo común a todos los animales

    def hacer_sonido_DAAC(self):
        return "Un animal hace un sonido."  # Método base para el sonido

    def moverse_DAAC(self):
        return f"{self.nombre_DAAC} se está moviendo."  # Método común a todos los animales


class PerroDAAC(AnimalDAAC):  # Perro hereda de Animal
    def __init__(self, nombre_DAAC, raza_DAAC):
        super().__init__(nombre_DAAC)  # Llama al constructor de la clase base
        self.raza_DAAC = raza_DAAC  # Atributo específico de Perro

    def hacer_sonido_DAAC(self):
        return "Guau, guau!"  # Sobrescribe el método hacer_sonido

    def ladrar_DAAC(self):
        return f"{self.nombre_DAAC} está ladrando."  # Método específico de Perro


class GatoDAAC(AnimalDAAC):  # Gato hereda de Animal
    def __init__(self, nombre_DAAC, color_pelaje_DAAC):
        super().__init__(nombre_DAAC)  # Llama al constructor de la clase base
        self.color_pelaje_DAAC = color_pelaje_DAAC  # Atributo específico de Gato

    def hacer_sonido_DAAC(self):
        return "Miau, miau."  # Sobrescribe el método hacer_sonido

    def maullar_DAAC(self):
        return f"{self.nombre_DAAC} está maullando."  # Método específico de Gato


# Uso de las clases
animal_generico_DAAC = AnimalDAAC("Bicho")
print(animal_generico_DAAC.hacer_sonido_DAAC())
print(animal_generico_DAAC.moverse_DAAC())

perro1_DAAC = PerroDAAC("Fido", "Golden Retriever")
print(perro1_DAAC.hacer_sonido_DAAC())  # Sonido específico de Perro
print(perro1_DAAC.moverse_DAAC())  # Hereda el método moverse
print(perro1_DAAC.ladrar_DAAC())  # Método específico de Perro

gato1_DAAC = GatoDAAC("Garfield", "Naranja")
print(gato1_DAAC.hacer_sonido_DAAC())  # Sonido específico de Gato
print(gato1_DAAC.moverse_DAAC())  # Hereda el método moverse
print(gato1_DAAC.maullar_DAAC())  # Método específico de Gato
