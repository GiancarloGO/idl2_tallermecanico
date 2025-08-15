from config import get_connection

class ServicioRepository:
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM servicios")
        data = cursor.fetchall()
        cursor.close(); conn.close()
        return data

    def get_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM servicios WHERE id=%s", (id,))
        data = cursor.fetchone()
        cursor.close(); conn.close()
        return data

    def create(self, nombre, precio):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO servicios (nombre, precio) VALUES (%s, %s)",
            (nombre, precio)
        )
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close(); conn.close()
        return last_id

    def update(self, id, nombre, precio):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE servicios SET nombre=%s, precio=%s WHERE id=%s",
            (nombre, precio, id)
        )
        conn.commit()
        cursor.close(); conn.close()
        return True

    def delete(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM servicios WHERE id=%s", (id,))
        conn.commit()
        cursor.close(); conn.close()
        return True
