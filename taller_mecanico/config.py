import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Cambiar si usas otro usuario
        password="",  # Cambiar si tienes contraseña
        database="taller_mecanico"
    )
