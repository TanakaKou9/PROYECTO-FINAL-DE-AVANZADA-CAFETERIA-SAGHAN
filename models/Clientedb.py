from sqlalchemy import Column, String
from database.init_db import Base


class ClienteDB(Base):
    __tablename__ = "clientes"

    id_cliente = Column(String, primary_key=True)
    nombre = Column(String, nullable=False)
    telefono = Column(String, nullable=False)
    direccion = Column(String, nullable=False)