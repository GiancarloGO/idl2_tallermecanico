from config import get_connection

class VehiculoRepository:
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT v.*, c.nombre AS cliente_nombre
            FROM vehiculos v
            JOIN clientes c ON c.id = v.cliente_id
        """)
        data = cursor.fetchall()
        cursor.close(); conn.close()
        return data

    def get_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT v.*, c.nombre AS cliente_nombre
            FROM vehiculos v
            JOIN clientes c ON c.id = v.cliente_id
            WHERE v.id = %s
        """, (id,))
        data = cursor.fetchone()
        cursor.close(); conn.close()
        return data

    def create(self, cliente_id, marca, modelo, anio):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO vehiculos (cliente_id, marca, modelo, anio) VALUES (%s, %s, %s, %s)",
            (cliente_id, marca, modelo, anio)
        )
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close(); conn.close()
        return last_id

    def update(self, id, cliente_id, marca, modelo, anio):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE vehiculos SET cliente_id=%s, marca=%s, modelo=%s, anio=%s WHERE id=%s",
            (cliente_id, marca, modelo, anio, id)
        )
        conn.commit()
        cursor.close(); conn.close()
        return True

    def delete(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM vehiculos WHERE id=%s", (id,))
        conn.commit()
        cursor.close(); conn.close()
        return True
