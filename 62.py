class Mascota_DAAC:
    def __init__(self, nombre, edad, especie):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.hambre = 50
        self.energia = 100
        self.felicidad = 75

    def comer_DAAC(self, cantidad=10):
        self.hambre = max(0, self.hambre - cantidad)
        self.energia = min(100, self.energia + cantidad // 2)
        self.felicidad = min(100, self.felicidad + 5)
        return f"¡{self.nombre} comió! Hambre: {self.hambre}, Energía: {self.energia}, Felicidad: {self.felicidad}"

    def dormir_DAAC(self, horas=8):
        recuperacion = horas * 10
        self.energia = min(100, self.energia + recuperacion)
        self.hambre = min(100, self.hambre + horas * 2)
        return f"{self.nombre} durmió {horas} horas. Energía: {self.energia}, Hambre: {self.hambre}"

    def jugar_DAAC(self, minutos=30):
        gasto_energia = minutos // 2
        aumento_felicidad = minutos // 3
        if self.energia < gasto_energia:
            return f"{self.nombre} está demasiado cansado para jugar."
        self.energia = max(0, self.energia - gasto_energia)
        self.felicidad = min(100, self.felicidad + aumento_felicidad)
        self.hambre = min(100, self.hambre + minutos // 5)
        return f"{self.nombre} jugó {minutos} minutos. Energía: {self.energia}, Felicidad: {self.felicidad}, Hambre: {self.hambre}"

    def estado_DAAC(self):
        return f"{self.nombre} - Hambre: {self.hambre}, Energía: {self.energia}, Felicidad: {self.felicidad}"


if __name__ == "__main__":
    mascota_daac = Mascota_DAAC("Fido", 3, "Perro")
    print(mascota_daac.estado_DAAC())
    print(mascota_daac.comer_DAAC(15))
    print(mascota_daac.jugar_DAAC(20))
    print(mascota_daac.dormir_DAAC(5))
    print(mascota_daac.estado_DAAC())
