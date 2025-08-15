class ClienteService:
    def __init__(self, dao):
        self.dao = dao

    def get_all(self):
        return self.dao.listar()

    def get_by_id(self, id):
        return self.dao.obtener(id)

    def create(self, data):
        if not data.get("nombre") or not data.get("telefono"):
            raise ValueError("Nombre y teléfono son obligatorios")
        return self.dao.crear(data)

    def update(self, id, data):
        if not id:
            raise ValueError("ID requerido")
        if not data.get("nombre") or not data.get("telefono"):
            raise ValueError("Nombre y teléfono son obligatorios")
        return self.dao.actualizar(id, data)

    def delete(self, id):
        return self.dao.eliminar(id)
