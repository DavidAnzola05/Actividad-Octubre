class EstudianteDAAC:
    def __init__(self, nombre_DAAC, id_estudiante_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.id_estudiante_DAAC = id_estudiante_DAAC
        self.calificaciones_DAAC = []

    def agregar_calificacion_DAAC(self, calificacion_DAAC):
        if 0 <= calificacion_DAAC <= 100:
            self.calificaciones_DAAC.append(calificacion_DAAC)
            return f"Calificación {calificacion_DAAC} agregada a {self.nombre_DAAC}."
        else:
            return "Calificación inválida. Debe estar entre 0 y 100."

    def obtener_promedio_DAAC(self):
        if not self.calificaciones_DAAC:
            return "El estudiante aún no tiene calificaciones."
        return sum(self.calificaciones_DAAC) / len(self.calificaciones_DAAC)

    def mostrar_info_DAAC(self):
        promedio_DAAC = self.obtener_promedio_DAAC()
        if isinstance(promedio_DAAC, float):
            return f"Estudiante: {self.nombre_DAAC} (ID: {self.id_estudiante_DAAC}) | Calificaciones: {self.calificaciones_DAAC} | Promedio: {promedio_DAAC:.2f}"
        else:
            return f"Estudiante: {self.nombre_DAAC} (ID: {self.id_estudiante_DAAC}) | Calificaciones: {self.calificaciones_DAAC} | Promedio: {promedio_DAAC}"

estudiante1_DAAC = EstudianteDAAC("Ana García", "E101")
print(estudiante1_DAAC.mostrar_info_DAAC())
print(estudiante1_DAAC.agregar_calificacion_DAAC(85))
print(estudiante1_DAAC.agregar_calificacion_DAAC(90))
print(estudiante1_DAAC.agregar_calificacion_DAAC(78))
print(estudiante1_DAAC.agregar_calificacion_DAAC(105))
print(estudiante1_DAAC.mostrar_info_DAAC())
print(f"El promedio de {estudiante1_DAAC.nombre_DAAC} es: {estudiante1_DAAC.obtener_promedio_DAAC():.2f}")

estudiante2_DAAC = EstudianteDAAC("Juan Pérez", "E102")
print(estudiante2_DAAC.agregar_calificacion_DAAC(70))
print(estudiante2_DAAC.agregar_calificacion_DAAC(65))
print(estudiante2_DAAC.mostrar_info_DAAC())
