class OrdenService:
    def __init__(self, dao):
        self.dao = dao

    def get_all(self):
        return self.dao.listar()

    def get_by_id(self, id):
        return self.dao.obtener(id)

    def create(self, data):
        required = ["cliente_id", "vehiculo_id", "servicio_id", "fecha", "estado"]
        for k in required:
            if not data.get(k):
                raise ValueError(f"{k} es obligatorio")
        return self.dao.crear(data)

    def update(self, id, data):
        if not id:
            raise ValueError("ID requerido")
        required = ["cliente_id", "vehiculo_id", "servicio_id", "fecha", "estado"]
        for k in required:
            if not data.get(k):
                raise ValueError(f"{k} es obligatorio")
        return self.dao.actualizar(id, data)

    def delete(self, id):
        return self.dao.eliminar(id)
