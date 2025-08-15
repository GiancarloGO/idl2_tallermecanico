class ServicioDAO:
    def __init__(self, repository):
        self.repository = repository

    def listar(self):
        return self.repository.get_all()

    def obtener(self, id):
        return self.repository.get_by_id(id)

    def crear(self, data):
        return self.repository.create(
            data["nombre"],
            data["precio"]
        )

    def actualizar(self, id, data):
        return self.repository.update(
            id,
            data["nombre"],
            data["precio"]
        )

    def eliminar(self, id):
        return self.repository.delete(id)
