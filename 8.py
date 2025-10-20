class EmpleadoDAAC:
    def __init__(self, nombre_DAAC, puesto_DAAC, salario_mensual_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.puesto_DAAC = puesto_DAAC
        self.salario_mensual_DAAC = salario_mensual_DAAC

    def obtener_salario_anual_DAAC(self):
        return self.salario_mensual_DAAC * 12

    def aplicar_aumento_DAAC(self, porcentaje_aumento_DAAC):
        if 0 < porcentaje_aumento_DAAC <= 100:
            aumento_DAAC = self.salario_mensual_DAAC * (porcentaje_aumento_DAAC / 100)
            self.salario_mensual_DAAC += aumento_DAAC
            return f"Salario de {self.nombre_DAAC} aumentado en {porcentaje_aumento_DAAC}%. Nuevo salario mensual: ${self.salario_mensual_DAAC:.2f}."
        else:
            return "El porcentaje de aumento debe estar entre 0 y 100."

    def mostrar_info_DAAC(self):
        return f"Empleado: {self.nombre_DAAC} | Puesto: {self.puesto_DAAC} | Salario Mensual: ${self.salario_mensual_DAAC:.2f} | Salario Anual: ${self.obtener_salario_anual_DAAC():.2f}"

empleado1_DAAC = EmpleadoDAAC("Carlos Ruiz", "Desarrollador", 3000)
print(empleado1_DAAC.mostrar_info_DAAC())
print(empleado1_DAAC.aplicar_aumento_DAAC(10))
print(empleado1_DAAC.mostrar_info_DAAC())
print(empleado1_DAAC.aplicar_aumento_DAAC(5))
print(empleado1_DAAC.mostrar_info_DAAC())
print(empleado1_DAAC.aplicar_aumento_DAAC(-2))

empleado2_DAAC = EmpleadoDAAC("Elena Martín", "Diseñadora", 2500)
print(empleado2_DAAC.mostrar_info_DAAC())
print(empleado2_DAAC.aplicar_aumento_DAAC(15))
print(empleado2_DAAC.mostrar_info_DAAC())
print(empleado2_DAAC.aplicar_aumento_DAAC(0))