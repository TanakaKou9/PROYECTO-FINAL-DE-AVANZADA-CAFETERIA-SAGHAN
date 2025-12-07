from flask import render_template, Blueprint


menu_bp = Blueprint("menu", __name__)

@menu_bp.route("/menu/<int:id_pedido>")
def menu():
    return render_template('menu.html')