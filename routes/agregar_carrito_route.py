from flask import session, redirect, flash, Blueprint
from services.Operaciones_carrito import agregar_carrito_service



agregar_carrito_bp = Blueprint("agregar", __name__)

@agregar_carrito_bp.route("/agregar/<int:producto_id>")
def agregar_carrito(producto_id):
    carrito = session.get("carrito", {})

    resultado = agregar_carrito_service(producto_id, carrito)

    if resultado is None:
        flash("Producto no existe", "error")
        return redirect("/menu")

    # guardar carrito actualizado en session
    session["carrito"] = carrito
    session.modified = True

    flash(f"{resultado['nombre']} agregado [{resultado['cantidad']}]", "success")
    return redirect("/menu")
