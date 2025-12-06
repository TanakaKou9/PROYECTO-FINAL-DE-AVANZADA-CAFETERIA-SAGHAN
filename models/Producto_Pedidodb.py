from sqlalchemy import Column, Integer, Float,  ForeignKey
from sqlalchemy.orm import relationship
from init_db import Base


class Producto_PedidoDB():
    __tablename__ = "pedido_detalles"

    id_detalle = Column(Integer, primary_key=True, autoincrement=True)

    id_pedido = Column(Integer, ForeignKey("pedidos.id_pedido"))
    id_producto = Column(Integer, ForeignKey("productos.id_producto"))

    cantidad = Column(Integer, nullable=False)
    subtotal = Column(Float, nullable=False)

    pedido = relationship("PedidoDB", back_populates="detalles")
    producto = relationship("ProductoDB")