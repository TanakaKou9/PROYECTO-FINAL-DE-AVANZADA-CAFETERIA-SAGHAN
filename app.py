from flask import Flask, render_template
import webbrowser
import threading
from database.init_db import crear_bd, guardar_productos

# APP


app = Flask(__name__)
app.secret_key = "clave-super-secreta"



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

