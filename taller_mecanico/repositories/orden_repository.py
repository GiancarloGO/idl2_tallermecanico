from config import get_connection

class OrdenRepository:
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT o.*, c.nombre AS cliente_nombre, v.marca, v.modelo, s.nombre AS servicio_nombre
            FROM ordenes o
            JOIN clientes c ON c.id = o.cliente_id
            JOIN vehiculos v ON v.id = o.vehiculo_id
            JOIN servicios s ON s.id = o.servicio_id
            ORDER BY o.fecha DESC, o.id DESC
        """)
        data = cursor.fetchall()
        cursor.close(); conn.close()
        return data

    def get_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT o.*, c.nombre AS cliente_nombre, v.marca, v.modelo, s.nombre AS servicio_nombre
            FROM ordenes o
            JOIN clientes c ON c.id = o.cliente_id
            JOIN vehiculos v ON v.id = o.vehiculo_id
            JOIN servicios s ON s.id = o.servicio_id
            WHERE o.id = %s
        """, (id,))
        data = cursor.fetchone()
        cursor.close(); conn.close()
        return data

    def create(self, cliente_id, vehiculo_id, servicio_id, fecha, estado):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO ordenes (cliente_id, vehiculo_id, servicio_id, fecha, estado)
            VALUES (%s, %s, %s, %s, %s)
        """, (cliente_id, vehiculo_id, servicio_id, fecha, estado))
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close(); conn.close()
        return last_id

    def update(self, id, cliente_id, vehiculo_id, servicio_id, fecha, estado):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE ordenes
            SET cliente_id=%s, vehiculo_id=%s, servicio_id=%s, fecha=%s, estado=%s
            WHERE id=%s
        """, (cliente_id, vehiculo_id, servicio_id, fecha, estado, id))
        conn.commit()
        cursor.close(); conn.close()
        return True

    def delete(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM ordenes WHERE id=%s", (id,))
        conn.commit()
        cursor.close(); conn.close()
        return True
