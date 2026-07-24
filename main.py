"""
Aplicación CRUD desarrollada con:
- Programación Orientada a Objetos
- CustomTkinter
- SQLite3
"""

from Model.Producto import Producto
from View.MainView import MainView


def run():

    producto_modelo = Producto()

    try:
        app = MainView(producto_modelo)
        app.iniciar()

    finally:
        producto_modelo.cerrar_conexion()


if __name__ == "__main__":
    run()