from sqlalchemy.orm import declarative_base
from sqlalchemy.exc import SQLAlchemyError
from models.Productodb import ProductoDB
from database import SessionLocal, engine

Base = declarative_base()

def guardar_productos():
    session = SessionLocal()
    try:
        if session.query(ProductoDB).count() > 0:
            print("Productos ya existen. No se vuelven a insertar.")
            session.close()
            return  #No duplicar

        print("Insertando productos")

        #Productos nombre, precio, descripcion, tipo
        # Producto 1 – Capuccino
        capuccino = ProductoDB(
            id_producto=1,
            nombre="Capuchino",
            precio=8000,
            descripcion="Café suave con espuma cremosa.",
            tipo="bebida caliente"
        )
        session.add(capuccino)

        # Producto 2 – Latte
        latte = ProductoDB(
            id_producto=2,
            nombre="Latte",
            precio=7500,
            descripcion="Deliciosa mezcla de leche y café.",
            tipo="bebida caliente"
        )
        session.add(latte)

        # Producto 3 – Mocha
        moca = ProductoDB(
            id_producto=3,
            nombre="Moca",
            precio=9000,
            descripcion="Perfecto balance de chocolate y café.",
            tipo="bebida caliente"
        )
        session.add(moca)

        # Producto 4 – Croissant
        croissant = ProductoDB(
            id_producto=9,
            nombre="Croissant",
            precio=5000,
            descripcion="Hojaldre francés recién horneado.",
            tipo="panadería"
        )
        session.add(croissant)

        # Producto 5 – Cheesecake
        cheesecake = ProductoDB(
            id_producto=4,
            nombre="Cheesecake",
            precio=11000,
            descripcion="Clásico y suave, con toque dulce.",
            tipo="postre"
        )
        session.add(cheesecake)

        # Producto 6 – Leche de Fresa
        fresa = ProductoDB(
            id_producto=5,
            nombre="Leche de Fresa",
            precio=6000,
            descripcion="Refrescante leche con sabor a fresa.",
            tipo="bebida fría"
        )
        session.add(fresa)

        # Producto 7 – Matcha Latte
        matcha = ProductoDB(
            id_producto=6,
            nombre="Matcha Latte",
            precio=6000,
            descripcion="Sedoso Latte hecho con Matcha de calidad.",
            tipo="bebida caliente"
        )
        session.add(matcha)

        # Producto 8 – Malteada de Frutos Rojos
        malteada = ProductoDB(
            id_producto=7,
            nombre="Malteada de Frutos Rojos",
            precio=6000,
            descripcion="Malteada con el sabor de bayas.",
            tipo="bebida fría"
        )
        session.add(malteada)

        # Producto 9 – Té Helado de Durazno
        te_durazno = ProductoDB(
            id_producto=8,
            nombre="Té Helado de Durazno",
            precio=5500,
            descripcion="Refrescante té con sabor a durazno.",
            tipo="bebida fría"
        )
        session.add(te_durazno)

        cupcake = ProductoDB(
            id_producto=10,
            nombre="Cupcake",
            precio=5000,
            descripcion="Alegra tu dia con un cupcake",
            tipo="postre"
        )
        session.add(cupcake)

        session.commit()

    except SQLAlchemyError as e:
        session.rollback()
        print("Error al agregar. Transacción revertida.")
        print("Detalle:", e)
    finally:
        session.close()

def crear_bd():
    Base.metadata.create_all(bind=engine)
