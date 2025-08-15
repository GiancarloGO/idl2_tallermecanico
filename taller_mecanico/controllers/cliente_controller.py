from flask import Blueprint, request, jsonify
from repositories.cliente_repository import ClienteRepository
from dao.cliente_dao import ClienteDAO
from services.cliente_service import ClienteService

cliente_bp = Blueprint("cliente_bp", __name__)
repository = ClienteRepository()
dao = ClienteDAO(repository)
service = ClienteService(dao)

@cliente_bp.route("/clientes", methods=["GET"])
def listar_clientes():
    return jsonify(service.get_all())

@cliente_bp.route("/clientes/<int:id>", methods=["GET"])
def obtener_cliente(id):
    cliente = service.get_by_id(id)
    if cliente:
        return jsonify(cliente)
    return jsonify({"error": "No encontrado"}), 404

@cliente_bp.route("/clientes", methods=["POST"])
def crear_cliente():
    try:
        new_id = service.create(request.json or {})
        return jsonify({"id": new_id}), 201
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@cliente_bp.route("/clientes/<int:id>", methods=["PUT"])
def actualizar_cliente(id):
    try:
        service.update(id, request.json or {})
        return jsonify({"message": "Actualizado"})
    except (ValueError, KeyError) as e:
        return jsonify({"error": str(e)}), 400

@cliente_bp.route("/clientes/<int:id>", methods=["DELETE"])
def eliminar_cliente(id):
    service.delete(id)
    return jsonify({"message": "Eliminado"})
