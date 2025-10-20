import time
import sqlite3

class Temporizador_DAAC:
    def __enter__(self):
        self.inicio_DAAC = time.time()
        print("Temporizador iniciado...")
        return self
    def __exit__(self, tipo_DAAC, valor_DAAC, traza_DAAC):
        fin_DAAC = time.time()
        duracion_DAAC = fin_DAAC - self.inicio_DAAC
        print(f"Temporizador finalizado. Duración: {duracion_DAAC:.4f} segundos.")
        return False

class ConexionBD_DAAC:
    def __init__(self, nombre_bd_DAAC):
        self.nombre_bd_DAAC = nombre_bd_DAAC
        self.conexion_DAAC = None
    def __enter__(self):
        print(f"Abriendo conexión a la base de datos: {self.nombre_bd_DAAC}")
        self.conexion_DAAC = sqlite3.connect(self.nombre_bd_DAAC)
        return self.conexion_DAAC
    def __exit__(self, tipo_DAAC, valor_DAAC, traza_DAAC):
        if tipo_DAAC:
            print(f"Se detectó un error en la BD: {valor_DAAC}. Haciendo rollback.")
            self.conexion_DAAC.rollback()
        else:
            print("No hubo errores en la BD. Haciendo commit.")
            self.conexion_DAAC.commit()
        self.conexion_DAAC.close()
        print(f"Conexión a la base de datos {self.nombre_bd_DAAC} cerrada.")
        return False

print("--- Demostrando Context Managers ---")
with Temporizador_DAAC():
    print("Realizando una operación que consume tiempo...")
    time.sleep(1.5)
    print("Operación terminada.")

BD_DAAC = "mi_base_de_datos.db"

print("\n--- Escenario 1: Operación exitosa en la BD ---")
try:
    with ConexionBD_DAAC(BD_DAAC) as db_DAAC:
        cursor_DAAC = db_DAAC.cursor()
        cursor_DAAC.execute("DROP TABLE IF EXISTS productos")
        cursor_DAAC.execute("CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT, precio REAL)")
        cursor_DAAC.execute("INSERT INTO productos (nombre, precio) VALUES ('Laptop', 1200.00)")
        cursor_DAAC.execute("INSERT INTO productos (nombre, precio) VALUES ('Ratón', 25.50)")
    with ConexionBD_DAAC(BD_DAAC) as db_DAAC:
        cursor_DAAC = db_DAAC.cursor()
        cursor_DAAC.execute("SELECT * FROM productos")
        print("Productos guardados:")
        for fila_DAAC in cursor_DAAC.fetchall():
            print(fila_DAAC)
except Exception as e_DAAC:
    print(f"Error inesperado en escenario 1: {e_DAAC}")

print("\n--- Escenario 2: Operación fallida en la BD ---")
try:
    with ConexionBD_DAAC(BD_DAAC) as db_DAAC:
        cursor_DAAC = db_DAAC.cursor()
        cursor_DAAC.execute("INSERT INTO productos (nombre, precio) VALUES ('Teclado', 75.00)")
        print("Intentando generar un error...")
        raise ValueError("Simulando un error durante la transacción")
        cursor_DAAC.execute("INSERT INTO productos (nombre, precio) VALUES ('Webcam', 50.00)")
except ValueError as e_DAAC:
    print(f"Capturado el error simulado: {e_DAAC}")

print("\nVerificando si 'Teclado' fue insertado (debería ser no):")
with ConexionBD_DAAC(BD_DAAC) as db_DAAC:
    cursor_DAAC = db_DAAC.cursor()
    cursor_DAAC.execute("SELECT * FROM productos WHERE nombre = 'Teclado'")
    if cursor_DAAC.fetchone():
        print("Error: 'Teclado' fue insertado, el rollback falló.")
    else:
        print("Correcto: 'Teclado' NO fue insertado. El rollback funcionó.")
