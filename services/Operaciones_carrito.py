
from database import SessionLocal, PedidoDetalle, ClienteDB, PedidoDB
from datetime import datetime
from models import ProductoDB
from Worker import agregar_a_cola



def agregar_carrito_service(producto_id, carrito):
    db = SessionLocal()
    producto = db.query(ProductoDB).filter_by(id_producto=producto_id).first()
    db.close()

    if not producto:
        return None  # indicar que no existe

    str_id = str(producto.id_producto)

    if str_id not in carrito:
        carrito[str_id] = {
            "nombre": producto.nombre,
            "precio": float(producto.precio),
            "cantidad": 0
        }

    carrito[str_id]["cantidad"] += 1

    return carrito[str_id]


def eliminar(self, carrito, producto_id):
        
        if producto_id in carrito:
            carrito[producto_id]["cantidad"] -= 1
            # Si llega a 0, se elimina del carrito
            if carrito[producto_id]["cantidad"] <= 0:
                del carrito[producto_id]
            return carrito, True  # Retorna el carrito modificado y éxito
        return carrito, False  # Retorna el carrito sin cambios y fallo



def finalizar_compra(nombre, direccion, telefono, cedula, pago, fecha):

    def finalizar_compra(self, carrito, cedula, nombre, direccion, telefono, pago, total):
        db = SessionLocal()
        try:
            # Buscar o crear cliente
            cliente = db.query(ClienteDB).filter_by(id_cliente=cedula).first()
            if not cliente:
                cliente = ClienteDB(
                    id_cliente=cedula,
                    nombre=nombre,
                    direccion=direccion,
                    telefono=telefono
                )
                db.add(cliente)
                db.commit()
                db.refresh(cliente)
            # Crear pedido
            pedido = PedidoDB(
                fecha=datetime.now(),
                metodo_pago=pago,
                total=total,
                estado="En cola",
                cliente=cliente
            )
            db.add(pedido)
            db.commit()
            db.refresh(pedido)
            # Guardar detalles en la BD
            for producto_id_str, item in carrito.items():
                detalle = PedidoDetalle(
                    id_pedido=pedido.id_pedido,
                    id_producto=int(producto_id_str),
                    cantidad=item["cantidad"],
                    subtotal=item["precio"] * item["cantidad"]
                )
                db.add(detalle)
            db.commit()
            # Enviar pedido a la cola
            agregar_a_cola(pedido.id_pedido, callback=print)
            return pedido, True  # Retorna el pedido y éxito
        except Exception as e:
            print(f"Error en finalizar_compra: {e}")
            db.rollback()
            return None, False  # Retorna None y fallo
        finally:
            db.close()

    