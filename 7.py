class LibroDAAC:
    def __init__(self, titulo_DAAC, autor_DAAC):
        self.titulo_DAAC = titulo_DAAC
        self.autor_DAAC = autor_DAAC
        self.disponible_DAAC = True

    def prestar_libro_DAAC(self):
        if self.disponible_DAAC:
            self.disponible_DAAC = False
            return f"'{self.titulo_DAAC}' ha sido prestado."
        else:
            return f"'{self.titulo_DAAC}' no está disponible para préstamo en este momento."

    def devolver_libro_DAAC(self):
        if not self.disponible_DAAC:
            self.disponible_DAAC = True
            return f"'{self.titulo_DAAC}' ha sido devuelto."
        else:
            return f"'{self.titulo_DAAC}' ya está en la biblioteca."

    def mostrar_estado_DAAC(self):
        estado_DAAC = "Disponible" if self.disponible_DAAC else "Prestado"
        return f"Libro: '{self.titulo_DAAC}' de {self.autor_DAAC} | Estado: {estado_DAAC}"

libro1_DAAC = LibroDAAC("Cien años de soledad", "Gabriel García Márquez")
print(libro1_DAAC.mostrar_estado_DAAC())
print(libro1_DAAC.prestar_libro_DAAC())
print(libro1_DAAC.mostrar_estado_DAAC())
print(libro1_DAAC.prestar_libro_DAAC())
print(libro1_DAAC.devolver_libro_DAAC())
print(libro1_DAAC.mostrar_estado_DAAC())
print(libro1_DAAC.devolver_libro_DAAC())

libro2_DAAC = LibroDAAC("Don Quijote de la Mancha", "Miguel de Cervantes")
print(libro2_DAAC.mostrar_estado_DAAC())
print(libro2_DAAC.prestar_libro_DAAC())
print(libro2_DAAC.mostrar_estado_DAAC())
