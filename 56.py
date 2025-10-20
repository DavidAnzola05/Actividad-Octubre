from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

Base_DAAC = declarative_base()

class Producto_DAAC(Base_DAAC):
    __tablename__ = 'productos_DAAC'
    id_DAAC = Column(Integer, primary_key=True)
    nombre_DAAC = Column(String(50), nullable=False)
    precio_DAAC = Column(Integer)

    def __repr__(self):
        return f"Producto_DAAC(id_DAAC={self.id_DAAC}, nombre_DAAC='{self.nombre_DAAC}', precio_DAAC={self.precio_DAAC})"

engine_DAAC = create_engine('sqlite:///:memory:', echo=True)
Base_DAAC.metadata.create_all(engine_DAAC)
Session_DAAC = sessionmaker(bind=engine_DAAC)
session_DAAC = Session_DAAC()

producto1_DAAC = Producto_DAAC(nombre_DAAC='Laptop', precio_DAAC=1200)
producto2_DAAC = Producto_DAAC(nombre_DAAC='Mouse', precio_DAAC=25)
session_DAAC.add(producto1_DAAC)
session_DAAC.add(producto2_DAAC)
session_DAAC.commit()

for producto_DAAC in session_DAAC.query(Producto_DAAC).all():
    print(producto_DAAC)

mouse_DAAC = session_DAAC.query(Producto_DAAC).filter_by(nombre_DAAC='Mouse').first()
if mouse_DAAC:
    mouse_DAAC.precio_DAAC = 30
    session_DAAC.commit()

laptop_DAAC = session_DAAC.query(Producto_DAAC).filter_by(nombre_DAAC='Laptop').first()
if laptop_DAAC:
    session_DAAC.delete(laptop_DAAC)
    session_DAAC.commit()

for producto_DAAC in session_DAAC.query(Producto_DAAC).all():
    print(producto_DAAC)

session_DAAC.close()
