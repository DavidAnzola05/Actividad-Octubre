class EmpleadoDAAC:
    def __init__(self, nombre_DAAC, salario_DAAC):
        self.nombre_DAAC = nombre_DAAC
        self.salario_DAAC = salario_DAAC

    def get_salario_anual_DAAC(self):
        return self.salario_DAAC * 12

    def mostrar_info_DAAC(self):
        return f"Empleado: {self.nombre_DAAC}, Salario mensual: ${self.salario_DAAC:.2f}"


class GerenteDAAC(EmpleadoDAAC):
    def __init__(self, nombre_DAAC, salario_DAAC, departamento_DAAC):
        super().__init__(nombre_DAAC, salario_DAAC)
        self.departamento_DAAC = departamento_DAAC

    def asignar_tarea_DAAC(self, tarea_DAAC, empleado_DAAC):
        return f"{self.nombre_DAAC} (Gerente de {self.departamento_DAAC}) asigna '{tarea_DAAC}' a {empleado_DAAC.nombre_DAAC}."

    def calcular_bonus_DAAC(self):
        return self.salario_DAAC * 0.15


class DesarrolladorDAAC(EmpleadoDAAC):
    def __init__(self, nombre_DAAC, salario_DAAC, lenguaje_principal_DAAC):
        super().__init__(nombre_DAAC, salario_DAAC)
        self.lenguaje_principal_DAAC = lenguaje_principal_DAAC

    def escribir_codigo_DAAC(self):
        return f"{self.nombre_DAAC} está escribiendo código en {self.lenguaje_principal_DAAC}."

    def calcular_bonus_DAAC(self):
        return self.salario_DAAC * 0.10


empleado_base_DAAC = EmpleadoDAAC("Juan Pérez", 3000)
print(empleado_base_DAAC.mostrar_info_DAAC())
print(f"Salario anual de {empleado_base_DAAC.nombre_DAAC}: ${empleado_base_DAAC.get_salario_anual_DAAC():.2f}")

gerente1_DAAC = GerenteDAAC("Ana García", 6000, "Marketing")
print(gerente1_DAAC.mostrar_info_DAAC())
print(f"Bonus de {gerente1_DAAC.nombre_DAAC}: ${gerente1_DAAC.calcular_bonus_DAAC():.2f}")
print(gerente1_DAAC.asignar_tarea_DAAC("Planificar campaña", empleado_base_DAAC))

desarrollador1_DAAC = DesarrolladorDAAC("Carlos Ruiz", 4500, "Python")
print(desarrollador1_DAAC.mostrar_info_DAAC())
print(f"Bonus de {desarrollador1_DAAC.nombre_DAAC}: ${desarrollador1_DAAC.calcular_bonus_DAAC():.2f}")
print(desarrollador1_DAAC.escribir_codigo_DAAC())
