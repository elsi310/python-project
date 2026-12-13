import sqlite3

conexion = sqlite3.connect("kiwi_local.db")
cursor = conexion.cursor()

# Tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS expedientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    caratula TEXT NOT NULL,
    comuna INTEGER NOT NULL
)
""")

# Expediente de ejemplo
cursor.execute("INSERT INTO expedientes (caratula, comuna) VALUES (?, ?)", ("Robo en Belgrano", 13))
conexion.commit()

# Leer los expedientes
cursor.execute("SELECT * FROM expedientes")
print("Expedientes en base:", cursor.fetchall())

conexion.close()