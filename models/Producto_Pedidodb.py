from sqlalchemy import Column, Integer, Float,  ForeignKey
from sqlalchemy.orm import relationship
from database.base import Base


class Producto_PedidoDB(Base):
    __tablename__ = "pedido_detalles"

    id_detalle = Column(Integer, primary_key=True, autoincrement=True)

    id_pedido = Column(Integer, ForeignKey("pedidos.id_pedido"))
    id_producto = Column(Integer, ForeignKey("productos.id_producto"))

    cantidad = Column(Integer, nullable=False)
    subtotal = Column(Float, nullable=False)

    pedido = relationship("PedidoDB", back_populates="producto_pedido")
    producto = relationship("ProductoDB")