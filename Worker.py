import threading
import time
import random
from database.init_db import SessionLocal
from models.Pedidodb import PedidoDB
from sqlalchemy.exc import SQLAlchemyError

# Cola de pedidos pendientes
cola_pedidos = []
lock_cola = threading.Lock()
MAX_EMPLEADOS = 4

# -----------------------------------------------------
# Función que procesa un pedido
# -----------------------------------------------------
def procesar_pedido(pedido_id, nombre_empleado, callback=None):
    """Simula procesamiento del pedido en un hilo"""
    try:
        db = SessionLocal()
        pedido = db.query(PedidoDB).filter_by(id_pedido=pedido_id).first()
        if not pedido:
            if callback:
                callback(f"[{nombre_empleado}] Pedido {pedido_id} no encontrado.")
            return

        # ---------- Preparación ----------
        pedido.estado = "En preparacion"
        db.commit()  # Guardar cambio inmediatamente
        tiempo_preparacion = random.randint(20, 30)  # Tiempo simulado más corto
        if callback:
            callback(f"[{nombre_empleado}] Pedido {pedido_id}: en preparación ({tiempo_preparacion}s)")
        time.sleep(tiempo_preparacion)

        # ---------- Entrega ----------
        pedido.estado = "Entregado"
        db.commit()  # Guardar estado final
        tiempo_entrega = random.randint(20, 30)
        if callback:
            callback(f"[{nombre_empleado}] Pedido {pedido_id}: preparado. Entrega ({tiempo_entrega}s)")
        time.sleep(tiempo_entrega)

        if callback:
            callback(f"[{nombre_empleado}] Pedido {pedido_id}: ENTREGADO exitosamente.")

    except SQLAlchemyError as e:
        if callback:
            callback(f"[{nombre_empleado}] ERROR procesando pedido {pedido_id}: {e}")
    finally:
        db.close()

# -----------------------------------------------------
# Hilo fijo de empleado
# -----------------------------------------------------
def empleado_worker(nombre_empleado):
    """Hilo permanente que atiende la cola de pedidos"""
    while True:
        pedido_id = None
        callback = None
        with lock_cola:
            if cola_pedidos:
                pedido_id, callback = cola_pedidos.pop(0)

        if pedido_id is not None:
            procesar_pedido(pedido_id, nombre_empleado, callback)
        else:
            time.sleep(1)  # Esperar si no hay pedidos

# -----------------------------------------------------
# Iniciar hilos de empleados fijos
# -----------------------------------------------------
for i in range(1, MAX_EMPLEADOS + 1):
    nombre = f"Empleado-{i}"
    hilo = threading.Thread(target=empleado_worker, args=(nombre,), daemon=True)
    hilo.start()
    print(f"[SISTEMA] Hilo creado: {nombre}")

# -----------------------------------------------------
# Función pública para agregar pedido a la cola
# -----------------------------------------------------
def agregar_a_cola(pedido_id, callback=None):
    """Agregar un pedido a la cola para que un empleado lo procese"""
    with lock_cola:
        cola_pedidos.append((pedido_id, callback))
    if callback:
        callback(f"[SISTEMA] Pedido {pedido_id} agregado a la cola")
