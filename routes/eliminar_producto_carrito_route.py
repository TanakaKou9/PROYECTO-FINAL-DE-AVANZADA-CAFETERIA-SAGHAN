from flask import request, jsonify, session, Blueprint
from services.Operaciones_carrito import Operaciones_carrito

eliminar_bp = Blueprint("/carrito", __name__)

@eliminar_bp.post("/eliminar") 
def eliminar():
    data = request.get_json(force=True)
    producto_id = str(data.get("producto_id"))

    carrito = session.get("carrito", {})

    operaciones = Operaciones_carrito()
    carrito_modificado, ok = operaciones.eliminar(carrito, producto_id)

    # Actualiza la sesión con el carrito modificado (Flask)
    session["carrito"] = carrito_modificado
    session.modified = True

    # Retorna el resultado como JSON (Flask)
    return jsonify({"ok": ok})
