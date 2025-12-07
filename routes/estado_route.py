from flask import jsonify, Blueprint
from models.Pedidodb import PedidoDB
from database.database import SessionLocal


estado_bp = Blueprint("estado", __name__)

@estado_bp.route("/estado/<int:id_pedido>")

def obtener_estado(id_pedido):
    db = SessionLocal()
    pedido = db.query(PedidoDB).filter_by(id_pedido=id_pedido).first()
    db.close()

    if not pedido:
        return jsonify({"estado": "desconocido"})

    return jsonify({"estado": pedido.estado})