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

nuevo_producto1_DAAC = Producto_DAAC(nombre_DAAC='Laptop DAAC', precio_DAAC=1200)
nuevo_producto2_DAAC = Producto_DAAC(nombre_DAAC='Mouse DAAC', precio_DAAC=25)
session_DAAC.add(nuevo_producto1_DAAC)
session_DAAC.add(nuevo_producto2_DAAC)
session_DAAC.commit()

print("Productos DAAC en la base de datos:")
for producto_DAAC in session_DAAC.query(Producto_DAAC).all():
    print(producto_DAAC)

print("\nProductos DAAC con precio mayor a 100:")
for producto_DAAC in session_DAAC.query(Producto_DAAC).filter(Producto_DAAC.precio_DAAC > 100):
    print(producto_DAAC)

mouse_DAAC = session_DAAC.query(Producto_DAAC).filter_by(nombre_DAAC='Mouse DAAC').first()
if mouse_DAAC:
    mouse_DAAC.precio_DAAC = 30
    session_DAAC.commit()
print(f"\nPrecio del Mouse DAAC actualizado: {mouse_DAAC}")

laptop_DAAC = session_DAAC.query(Producto_DAAC).filter_by(nombre_DAAC='Laptop DAAC').first()
if laptop_DAAC:
    session_DAAC.delete(laptop_DAAC)
    session_DAAC.commit()
print(f"\nLaptop DAAC eliminada. Productos DAAC restantes:")
for producto_DAAC in session_DAAC.query(Producto_DAAC).all():
    print(producto_DAAC)

session_DAAC.close()
print("\nSesión DAAC de SQLAlchemy cerrada.")
