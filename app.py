from flask import Flask, render_template
import webbrowser
import threading
from database.init_db import crear_bd, guardar_productos
from routes.finalizar_compra_route import finalizar_carrito_bp
from routes.carrito_route import carrito_bp
from routes.agregar_carrito_route import agregar_carrito_bp
from routes.estado_route import estado_bp
from routes.menu_route import menu_bp
from routes.eliminar_producto_carrito_route import eliminar_bp
from routes.pedido_route import pedido_bp

# APP


app = Flask(__name__)
app.secret_key = "clave-super-secreta"

# REGISTRAR BLUEPRINTS
app.register_blueprint(agregar_carrito_bp)
app.register_blueprint(carrito_bp)
app.register_blueprint(eliminar_bp)
app.register_blueprint(estado_bp)
app.register_blueprint(finalizar_carrito_bp)
app.register_blueprint(menu_bp)
app.register_blueprint(pedido_bp)


# RUTA PRINCIPAL


@app.route('/')
def home():
    return render_template('index.html')


# INICIAR APP Y ABRIR NAVEGADOR


def abrir_navegador():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    from werkzeug.serving import is_running_from_reloader

    print("\n=====================================")
    print("  Servidor Flask iniciado correctamente")
    print("  Este es el link del servidor local:")
    print("  http://127.0.0.1:5000")
    print("=====================================\n")

    
    if not is_running_from_reloader():
        threading.Timer(1, abrir_navegador).start()

    crear_bd()
    guardar_productos()

    app.run(debug=True)

