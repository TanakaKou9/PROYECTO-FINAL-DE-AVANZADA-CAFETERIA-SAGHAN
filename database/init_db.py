# database/init_db.py

from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError

from database.base import Base        
from models.Productodb import ProductoDB   


DATA_DIR = Path("datos")
DATA_DIR.mkdir(exist_ok=True)

DB_URL = f"sqlite:///{(DATA_DIR / 'cafeteria.db').as_posix()}"
engine = create_engine(DB_URL, echo=True, future=True)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    future=True
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def crear_bd():
    Base.metadata.create_all(bind=engine)


def guardar_productos():
    session = SessionLocal()
    try:
        # Evitar insertar productos duplicados
        if session.query(ProductoDB).count() > 0:
            print("Productos ya existen. No se vuelven a insertar.")
            return

        print("Insertando productos...")

        productos = [
            ProductoDB(
                id_producto=1,
                nombre="Capuchino",
                precio=8000,
                descripcion="Café suave con espuma cremosa.",
                tipo="bebida caliente"
            ),
            ProductoDB(
                id_producto=2,
                nombre="Latte",
                precio=7500,
                descripcion="Deliciosa mezcla de leche y café.",
                tipo="bebida caliente"
            ),
            ProductoDB(
                id_producto=3,
                nombre="Moca",
                precio=9000,
                descripcion="Balance perfecto de chocolate y café.",
                tipo="bebida caliente"
            ),
            ProductoDB(
                id_producto=9,
                nombre="Croissant",
                precio=5000,
                descripcion="Hojaldre francés recién horneado.",
                tipo="panadería"
            ),
            ProductoDB(
                id_producto=4,
                nombre="Cheesecake",
                precio=11000,
                descripcion="Clásico y suave, con toque dulce.",
                tipo="postre"
            ),
            ProductoDB(
                id_producto=5,
                nombre="Leche de Fresa",
                precio=6000,
                descripcion="Refrescante leche con sabor a fresa.",
                tipo="bebida fría"
            ),
            ProductoDB(
                id_producto=6,
                nombre="Matcha Latte",
                precio=6000,
                descripcion="Sedoso Latte con Matcha de calidad.",
                tipo="bebida caliente"
            ),
            ProductoDB(
                id_producto=7,
                nombre="Malteada de Frutos Rojos",
                precio=6000,
                descripcion="Malteada con el sabor de bayas.",
                tipo="bebida fría"
            ),
            ProductoDB(
                id_producto=8,
                nombre="Té Helado de Durazno",
                precio=5500,
                descripcion="Refrescante té sabor durazno.",
                tipo="bebida fría"
            ),
            ProductoDB(
                id_producto=10,
                nombre="Cupcake",
                precio=5000,
                descripcion="Alegra tu día con un cupcake.",
                tipo="postre"
            )
        ]

        session.add_all(productos)
        session.commit()

        print("Productos insertados correctamente.")

    except SQLAlchemyError as e:
        session.rollback()
        print("Error al agregar productos. Transacción revertida.")
        print("Detalle:", e)

    finally:
        session.close()
