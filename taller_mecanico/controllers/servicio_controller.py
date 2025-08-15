from flask import Blueprint, request, jsonify
from repositories.servicio_repository import ServicioRepository
from dao.servicio_dao import ServicioDAO
from services.servicio_service import ServicioService

servicio_bp = Blueprint("servicio_bp", __name__)
repository = ServicioRepository()
dao = ServicioDAO(repository)
service = ServicioService(dao)

@servicio_bp.route("/servicios", methods=["GET"])
def listar_servicios():
    return jsonify(service.get_all())

@servicio_bp.route("/servicios/<int:id>", methods=["GET"])
def obtener_servicio(id):
    servicio = service.get_by_id(id)
    if servicio:
        return jsonify(servicio)
    return jsonify({"error": "No encontrado"}), 404

@servicio_bp.route("/servicios", methods=["POST"])
def crear_servicio():
    try:
        new_id = service.create(request.json or {})
        return jsonify({"id": new_id}), 201
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@servicio_bp.route("/servicios/<int:id>", methods=["PUT"])
def actualizar_servicio(id):
    try:
        service.update(id, request.json or {})
        return jsonify({"message": "Actualizado"})
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@servicio_bp.route("/servicios/<int:id>", methods=["DELETE"])
def eliminar_servicio(id):
    service.delete(id)
    return jsonify({"message": "Eliminado"})
