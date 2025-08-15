class OrdenDAO:
    def __init__(self, repository):
        self.repository = repository

    def listar(self):
        return self.repository.get_all()

    def obtener(self, id):
        return self.repository.get_by_id(id)

    def crear(self, data):
        return self.repository.create(
            data["cliente_id"],
            data["vehiculo_id"],
            data["servicio_id"],
            data["fecha"],
            data["estado"]
        )

    def actualizar(self, id, data):
        return self.repository.update(
            id,
            data["cliente_id"],
            data["vehiculo_id"],
            data["servicio_id"],
            data["fecha"],
            data["estado"]
        )

    def eliminar(self, id):
        return self.repository.delete(id)
