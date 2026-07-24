import sqlite3


class Producto:
    BASE_DATOS = "sistema.db"

    def __init__(self, id_producto=None, nombre=None, precio=None, marca=None):
        self.id = id_producto
        self.nombre = nombre
        self.precio = precio
        self.marca = marca

        self.conexion = sqlite3.connect(self.BASE_DATOS)
        self.crear_tabla()

    def crear_tabla(self):
        cursor = self.conexion.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS producto (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL CHECK (precio >= 0),
                marca TEXT NOT NULL
            )
            """
        )

        self.conexion.commit()
        cursor.close()

    def guardar(self):
        cursor = self.conexion.cursor()

        cursor.execute(
            """
            INSERT INTO producto (id, nombre, precio, marca)
            VALUES (?, ?, ?, ?)
            """,
            (self.id, self.nombre, self.precio, self.marca)
        )

        self.conexion.commit()
        cursor.close()

    def buscar(self):
        cursor = self.conexion.cursor()

        cursor.execute(
            """
            SELECT id, nombre, precio, marca
            FROM producto
            WHERE id = ?
            """,
            (self.id,)
        )

        producto_encontrado = cursor.fetchone()
        cursor.close()

        return producto_encontrado

    def listar(self):
        cursor = self.conexion.cursor()

        cursor.execute(
            """
            SELECT id, nombre, precio, marca
            FROM producto
            ORDER BY nombre
            """
        )

        productos = cursor.fetchall()
        cursor.close()

        return productos

    def actualizar(self):
        cursor = self.conexion.cursor()

        cursor.execute(
            """
            UPDATE producto
            SET nombre = ?, precio = ?, marca = ?
            WHERE id = ?
            """,
            (self.nombre, self.precio, self.marca, self.id)
        )

        self.conexion.commit()
        cursor.close()

    def eliminar(self):
        cursor = self.conexion.cursor()

        cursor.execute(
            """
            DELETE FROM producto
            WHERE id = ?
            """,
            (self.id,)
        )

        self.conexion.commit()
        cursor.close()

    def cerrar_conexion(self):
        self.conexion.close()