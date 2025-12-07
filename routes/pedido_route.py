from flask import render_template, session, Blueprint


pedido_bp = Blueprint("pedido", __name__)

@pedido_bp.route("/pedido/<int:id_pedido>")
def pedido():
    carrito = session.get('carrito', {})
    total = sum(item["precio"] * item["cantidad"] for item in carrito.values())

    return render_template('pedido.html', items=carrito.values(), total=total)