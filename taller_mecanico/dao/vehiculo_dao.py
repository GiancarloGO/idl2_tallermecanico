class VehiculoDAO:
    def __init__(self, repository):
        self.repository = repository

    def listar(self):
        return self.repository.get_all()

    def obtener(self, id):
        return self.repository.get_by_id(id)

    def crear(self, data):
        return self.repository.create(
            data["cliente_id"],
            data["marca"],
            data["modelo"],
            data.get("anio")
        )

    def actualizar(self, id, data):
        return self.repository.update(
            id,
            data["cliente_id"],
            data["marca"],
            data["modelo"],
            data.get("anio")
        )

    def eliminar(self, id):
        return self.repository.delete(id)
