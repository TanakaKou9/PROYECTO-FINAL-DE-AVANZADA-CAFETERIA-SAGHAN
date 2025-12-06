from sqlalchemy import Column, Integer, String, Float
from database.init_db import Base

class ProductoDB(Base):
    __tablename__ = "productos"

    id_producto = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    precio = Column(Float, nullable=False)
    descripcion = Column(String, nullable=True)
    tipo = Column(String, nullable=True)