from abc import ABC, abstractmethod

class Juego_DAAC(ABC):
    def __init__(self, titulo_DAAC):
        if not isinstance(titulo_DAAC, str) or not titulo_DAAC.strip():
            raise ValueError("El título del juego no puede estar vacío.")
        self.titulo_DAAC = titulo_DAAC
        self.esta_jugando_DAAC = False

    @abstractmethod
    def iniciar_juego_DAAC(self):
        pass

    @abstractmethod
    def jugar_turno_DAAC(self):
        pass

    @abstractmethod
    def finalizar_juego_DAAC(self):
        pass

    def obtener_estado_DAAC(self):
        return f"El juego '{self.titulo_DAAC}' está {'en curso' if self.esta_jugando_DAAC else 'inactivo'}."


class JuegoMesa_DAAC(Juego_DAAC):
    def __init__(self, titulo_DAAC, num_jugadores_DAAC):
        super().__init__(titulo_DAAC)
        if not isinstance(num_jugadores_DAAC, int) or num_jugadores_DAAC < 1:
            raise ValueError("El número de jugadores debe ser un entero positivo.")
        self.num_jugadores_DAAC = num_jugadores_DAAC
        self.turno_actual_DAAC = 0

    def iniciar_juego_DAAC(self):
        print(f"Iniciando el juego de mesa '{self.titulo_DAAC}' para {self.num_jugadores_DAAC} jugadores.")
        self.esta_jugando_DAAC = True
        self.turno_actual_DAAC = 1

    def jugar_turno_DAAC(self):
        if self.esta_jugando_DAAC:
            print(f"'{self.titulo_DAAC}' - Turno {self.turno_actual_DAAC}: El jugador {self.turno_actual_DAAC % self.num_jugadores_DAAC + 1} mueve sus piezas.")
            self.turno_actual_DAAC += 1
            if self.turno_actual_DAAC > 3:
                self.finalizar_juego_DAAC()
        else:
            print(f"El juego '{self.titulo_DAAC}' no ha sido iniciado.")

    def finalizar_juego_DAAC(self):
        print(f"El juego de mesa '{self.titulo_DAAC}' ha terminado. ¡Gracias por jugar!")
        self.esta_jugando_DAAC = False
        self.turno_actual_DAAC = 0


class Videojuego_DAAC(Juego_DAAC):
    def __init__(self, titulo_DAAC, plataforma_DAAC):
        super().__init__(titulo_DAAC)
        if not isinstance(plataforma_DAAC, str) or not plataforma_DAAC.strip():
            raise ValueError("La plataforma del videojuego no puede estar vacía.")
        self.plataforma_DAAC = plataforma_DAAC
        self.nivel_actual_DAAC = 0

    def iniciar_juego_DAAC(self):
        print(f"Cargando videojuego '{self.titulo_DAAC}' en {self.plataforma_DAAC}. ¡Prepárate para la acción!")
        self.esta_jugando_DAAC = True
        self.nivel_actual_DAAC = 1

    def jugar_turno_DAAC(self):
        if self.esta_jugando_DAAC:
            print(f"'{self.titulo_DAAC}' - Jugando nivel {self.nivel_actual_DAAC}. Derrotando enemigos...")
            self.nivel_actual_DAAC += 1
            if self.nivel_actual_DAAC > 5:
                self.finalizar_juego_DAAC()
        else:
            print(f"El videojuego '{self.titulo_DAAC}' no ha sido iniciado.")

    def finalizar_juego_DAAC(self):
        print(f"El videojuego '{self.titulo_DAAC}' ha sido completado. ¡Victoria!")
        self.esta_jugando_DAAC = False
        self.nivel_actual_DAAC = 0


def gestionar_juego_DAAC(juego_DAAC):
    print(f"\n--- Gestionando {juego_DAAC.titulo_DAAC} ---")
    print(juego_DAAC.obtener_estado_DAAC())
    juego_DAAC.iniciar_juego_DAAC()
    print(juego_DAAC.obtener_estado_DAAC())
    for _ in range(4):
        juego_DAAC.jugar_turno_DAAC()
    print(juego_DAAC.obtener_estado_DAAC())


ajedrez_DAAC = JuegoMesa_DAAC("Ajedrez", 2)
zelda_DAAC = Videojuego_DAAC("The Legend of Zelda", "Nintendo Switch")

gestionar_juego_DAAC(ajedrez_DAAC)
gestionar_juego_DAAC(zelda_DAAC)
