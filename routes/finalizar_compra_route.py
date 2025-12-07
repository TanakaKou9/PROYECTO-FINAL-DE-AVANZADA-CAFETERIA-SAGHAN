from flask import  render_template, session, Blueprint, request, redirect, flash
from datetime import datetime
from services.Operaciones_carrito import Operaciones_carrito


finalizar_carrito_bp = Blueprint("carrito", __name__)

@finalizar_carrito_bp.route('/finalizar_compra', methods=['POST'])

def finalizar_compra():
    carrito = session.get('carrito', {})
    if not carrito:
        flash("El carrito está vacío, debe ingresar productos", "success")
        return redirect("/menu")
    
    # Extraer datos del formulario (Flask)
    nombre = request.form['nombre']
    direccion = request.form['direccion']
    telefono = request.form['telefono']
    cedula = request.form['cedula']
    pago = request.form['pago']
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

    total = sum(item['precio'] * item['cantidad'] for item in carrito.values())
    # Construir lista de items (Flask, pero lógica simple)
    items_para_ticket = []
    for producto_id_str, item in carrito.items():
        items_para_ticket.append({
            "nombre": item["nombre"],
            "precio": item["precio"],
            "cantidad": item["cantidad"],
            "subtotal": item["precio"] * item["cantidad"]
        })
        
    # Llamar al servicio con los datos
    operaciones = Operaciones_carrito()
    pedido, exito = operaciones.finalizar_compra(carrito, cedula, nombre, direccion, telefono, pago, total)
    if not exito:
        flash("Error al procesar el pedido", "error")
        return redirect("/menu")
    
    # Vaciar carrito (Flask)
    session["carrito"] = {}
    
    # Renderizar template (Flask)
    return render_template(
        'pedido.html',
        pedido_id=pedido.id_pedido,
        estado=pedido.estado,
        items=items_para_ticket,
        total=total,
        fecha=fecha
    )