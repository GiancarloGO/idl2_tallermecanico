from config import get_connection

class ClienteRepository:
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM clientes")
        data = cursor.fetchall()
        cursor.close(); conn.close()
        return data

    def get_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM clientes WHERE id=%s", (id,))
        data = cursor.fetchone()
        cursor.close(); conn.close()
        return data

    def create(self, nombre, telefono, email):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO clientes (nombre, telefono, email) VALUES (%s, %s, %s)",
            (nombre, telefono, email)
        )
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close(); conn.close()
        return last_id

    def update(self, id, nombre, telefono, email):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE clientes SET nombre=%s, telefono=%s, email=%s WHERE id=%s",
            (nombre, telefono, email, id)
        )
        conn.commit()
        cursor.close(); conn.close()
        return True

    def delete(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM clientes WHERE id=%s", (id,))
        conn.commit()
        cursor.close(); conn.close()
        return True
