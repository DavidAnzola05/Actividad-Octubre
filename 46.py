import sqlite3

conn_DAAC = sqlite3.connect('DAAC_base_de_datos.db')
cursor_DAAC = conn_DAAC.cursor()

cursor_DAAC.execute('''
CREATE TABLE IF NOT EXISTS usuarios_DAAC (
id_DAAC INTEGER PRIMARY KEY AUTOINCREMENT,
nombre_DAAC TEXT NOT NULL,
edad_DAAC INTEGER
)
''')
conn_DAAC.commit()

cursor_DAAC.execute("INSERT INTO usuarios_DAAC (nombre_DAAC, edad_DAAC) VALUES (?, ?)", ("Alice DAAC", 30))
cursor_DAAC.execute("INSERT INTO usuarios_DAAC (nombre_DAAC, edad_DAAC) VALUES (?, ?)", ("Bob DAAC", 24))
conn_DAAC.commit()

print("Usuarios DAAC en la base de datos:")
cursor_DAAC.execute("SELECT * FROM usuarios_DAAC")
for fila_DAAC in cursor_DAAC.fetchall():
    print(fila_DAAC)

cursor_DAAC.execute("UPDATE usuarios_DAAC SET edad_DAAC = ? WHERE nombre_DAAC = ?", (31, "Alice DAAC"))
conn_DAAC.commit()

cursor_DAAC.execute("DELETE FROM usuarios_DAAC WHERE nombre_DAAC = ?", ("Bob DAAC",))
conn_DAAC.commit()

print("\nUsuarios DAAC después de actualización y eliminación:")
cursor_DAAC.execute("SELECT * FROM usuarios_DAAC")
for fila_DAAC in cursor_DAAC.fetchall():
    print(fila_DAAC)

conn_DAAC.close()
print("\nConexión DAAC a la base de datos cerrada.")
