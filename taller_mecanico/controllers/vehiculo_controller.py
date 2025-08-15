from flask import Blueprint, request, jsonify
from repositories.vehiculo_repository import VehiculoRepository
from dao.vehiculo_dao import VehiculoDAO
from services.vehiculo_service import VehiculoService

vehiculo_bp = Blueprint("vehiculo_bp", __name__)
repository = VehiculoRepository()
dao = VehiculoDAO(repository)
service = VehiculoService(dao)

@vehiculo_bp.route("/vehiculos", methods=["GET"])
def listar_vehiculos():
    return jsonify(service.get_all())

@vehiculo_bp.route("/vehiculos/<int:id>", methods=["GET"])
def obtener_vehiculo(id):
    vehiculo = service.get_by_id(id)
    if vehiculo:
        return jsonify(vehiculo)
    return jsonify({"error": "No encontrado"}), 404

@vehiculo_bp.route("/vehiculos", methods=["POST"])
def crear_vehiculo():
    try:
        new_id = service.create(request.json or {})
        return jsonify({"id": new_id}), 201
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@vehiculo_bp.route("/vehiculos/<int:id>", methods=["PUT"])
def actualizar_vehiculo(id):
    try:
        service.update(id, request.json or {})
        return jsonify({"message": "Actualizado"})
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@vehiculo_bp.route("/vehiculos/<int:id>", methods=["DELETE"])
def eliminar_vehiculo(id):
    service.delete(id)
    return jsonify({"message": "Eliminado"})
