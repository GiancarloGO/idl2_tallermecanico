from flask import Blueprint, request, jsonify
from repositories.orden_repository import OrdenRepository
from dao.orden_dao import OrdenDAO
from services.orden_service import OrdenService

orden_bp = Blueprint("orden_bp", __name__)
repository = OrdenRepository()
dao = OrdenDAO(repository)
service = OrdenService(dao)

@orden_bp.route("/ordenes", methods=["GET"])
def listar_ordenes():
    return jsonify(service.get_all())

@orden_bp.route("/ordenes/<int:id>", methods=["GET"])
def obtener_orden(id):
    orden = service.get_by_id(id)
    if orden:
        return jsonify(orden)
    return jsonify({"error": "No encontrado"}), 404

@orden_bp.route("/ordenes", methods=["POST"])
def crear_orden():
    try:
        new_id = service.create(request.json or {})
        return jsonify({"id": new_id}), 201
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@orden_bp.route("/ordenes/<int:id>", methods=["PUT"])
def actualizar_orden(id):
    try:
        service.update(id, request.json or {})
        return jsonify({"message": "Actualizado"})
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@orden_bp.route("/ordenes/<int:id>", methods=["DELETE"])
def eliminar_orden(id):
    service.delete(id)
    return jsonify({"message": "Eliminado"})
