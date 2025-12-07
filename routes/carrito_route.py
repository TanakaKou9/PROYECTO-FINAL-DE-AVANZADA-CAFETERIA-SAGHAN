from flask import render_template, session, Blueprint
import app

carrito_bp = Blueprint("carrito", __name__)

@carrito_bp.route("/carrito")
def ver_carrito():
    carrito = session.get("carrito", {})
    print("Estado actual del carrito:", carrito)

    # Calcular total
    total = sum(item["precio"] * item["cantidad"] for item in carrito.values())

    return render_template(
        "carrito.html",
        items=carrito,
        total=total
    )
