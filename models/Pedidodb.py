from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database.init_db import Base


class PedidoDB(Base):
    __tablename__ = "pedidos"

    id_pedido = Column(Integer, primary_key=True, autoincrement=True)
    fecha = Column(DateTime, default=datetime.now)
    metodo_pago = Column(String, nullable=False)
    total = Column(Float, nullable=False)
    estado = Column(String, nullable=False)

    # Relación con cliente
    id_cliente = Column(Integer, ForeignKey("clientes.id_cliente"), nullable=False)
    cliente = relationship("ClienteDB", backref="pedidos")

    # Relación con detalles del pedido
    producto_pedido = relationship("Producto_Pedidodb", back_populates="pedido")