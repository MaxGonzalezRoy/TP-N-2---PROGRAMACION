import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

import customtkinter as ctk

class ProductosView:

    def __init__(self, ventana_principal, producto_modelo):
        self.producto_modelo = producto_modelo
        self.id_seleccionado = None

        self.frame = ctk.CTkFrame(
            master=ventana_principal
        )

        self.crear_interfaz()
        self.listar_productos()

    def crear_interfaz(self):

        titulo = ctk.CTkLabel(
            master=self.frame,
            text="Gestión de productos",
            font=("Arial", 26, "bold")
        )
        titulo.pack(pady=20)

        formulario = ctk.CTkFrame(master=self.frame)
        formulario.pack(
            fill="x",
            padx=25,
            pady=10
        )

        # Campo ID
        etiqueta_id = ctk.CTkLabel(
            master=formulario,
            text="ID:"
        )
        etiqueta_id.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        self.entrada_id = ctk.CTkEntry(
            master=formulario,
            placeholder_text="Ejemplo: coloca aqui el ID"
        )
        self.entrada_id.grid(
            row=0,
            column=1,
            padx=10,
            pady=10,
            sticky="ew"
        )

        # Campo nombre
        etiqueta_nombre = ctk.CTkLabel(
            master=formulario,
            text="Nombre:"
        )
        etiqueta_nombre.grid(
            row=1,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        self.entrada_nombre = ctk.CTkEntry(
            master=formulario,
            placeholder_text="Nombre del producto"
        )
        self.entrada_nombre.grid(
            row=1,
            column=1,
            padx=10,
            pady=10,
            sticky="ew"
        )

        # Campo precio
        etiqueta_precio = ctk.CTkLabel(
            master=formulario,
            text="Precio:"
        )
        etiqueta_precio.grid(
            row=2,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        self.entrada_precio = ctk.CTkEntry(
            master=formulario,
            placeholder_text="Ejemplo: 25000"
        )
        self.entrada_precio.grid(
            row=2,
            column=1,
            padx=10,
            pady=10,
            sticky="ew"
        )

        # Campo marca
        etiqueta_marca = ctk.CTkLabel(
            master=formulario,
            text="Marca:"
        )
        etiqueta_marca.grid(
            row=3,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        self.entrada_marca = ctk.CTkEntry(
            master=formulario,
            placeholder_text="Marca del producto"
        )
        self.entrada_marca.grid(
            row=3,
            column=1,
            padx=10,
            pady=10,
            sticky="ew"
        )

        formulario.grid_columnconfigure(1, weight=1)

        # Botones CRUD
        contenedor_botones = ctk.CTkFrame(
            master=self.frame,
            fg_color="transparent"
        )
        contenedor_botones.pack(pady=15)

        boton_guardar = ctk.CTkButton(
            master=contenedor_botones,
            text="Guardar",
            command=self.guardar_producto
        )
        boton_guardar.grid(row=0, column=0, padx=8)

        boton_buscar = ctk.CTkButton(
            master=contenedor_botones,
            text="Buscar",
            command=self.buscar_producto
        )
        boton_buscar.grid(row=0, column=1, padx=8)

        boton_actualizar = ctk.CTkButton(
            master=contenedor_botones,
            text="Actualizar",
            command=self.actualizar_producto
        )
        boton_actualizar.grid(row=0, column=2, padx=8)

        boton_eliminar = ctk.CTkButton(
            master=contenedor_botones,
            text="Eliminar",
            command=self.eliminar_producto,
            fg_color="#B22222",
            hover_color="#8B0000"
        )
        boton_eliminar.grid(row=0, column=3, padx=8)

        boton_limpiar = ctk.CTkButton(
            master=contenedor_botones,
            text="Limpiar",
            command=self.limpiar_campos
        )
        boton_limpiar.grid(row=0, column=4, padx=8)

        # Tabla
        contenedor_tabla = ctk.CTkFrame(master=self.frame)
        contenedor_tabla.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        columnas = ("id", "nombre", "precio", "marca")

        self.tabla = ttk.Treeview(
            contenedor_tabla,
            columns=columnas,
            show="headings",
            height=15
        )

        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("precio", text="Precio")
        self.tabla.heading("marca", text="Marca")

        self.tabla.column("id", width=80, anchor="center")
        self.tabla.column("nombre", width=250)
        self.tabla.column("precio", width=150, anchor="center")
        self.tabla.column("marca", width=200)

        self.tabla.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_producto
        )

    def obtener_datos_formulario(self):
        id_texto = self.entrada_id.get().strip()
        nombre = self.entrada_nombre.get().strip()
        precio_texto = self.entrada_precio.get().strip()
        marca = self.entrada_marca.get().strip()

        if not id_texto or not nombre or not precio_texto or not marca:
            raise ValueError("Todos los campos son obligatorios.")

        try:
            id_producto = int(id_texto)
        except ValueError as error:
            raise ValueError(
                "El ID debe ser un número entero."
            ) from error

        try:
            precio = float(precio_texto)
        except ValueError as error:
            raise ValueError(
                "El precio debe ser un número válido."
            ) from error

        if id_producto <= 0:
            raise ValueError("El ID debe ser mayor que cero.")

        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        return id_producto, nombre, precio, marca

    def guardar_producto(self):
        try:
            id_producto, nombre, precio, marca = (
                self.obtener_datos_formulario()
            )

            self.producto_modelo.id = id_producto
            self.producto_modelo.nombre = nombre
            self.producto_modelo.precio = precio
            self.producto_modelo.marca = marca

            self.producto_modelo.guardar()

            messagebox.showinfo(
                "Producto guardado",
                "El producto fue registrado correctamente."
            )

            self.limpiar_campos()
            self.listar_productos()

        except ValueError as error:
            messagebox.showwarning(
                "Datos inválidos",
                str(error)
            )

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Error",
                "Ya existe un producto con ese ID."
            )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    def buscar_producto(self):
        id_texto = self.entrada_id.get().strip()

        if not id_texto:
            messagebox.showwarning(
                "Dato faltante",
                "Ingresá el ID del producto."
            )
            return

        try:
            self.producto_modelo.id = int(id_texto)
            producto = self.producto_modelo.buscar()

            if producto is None:
                messagebox.showinfo(
                    "Resultado",
                    "No se encontró un producto con ese ID."
                )
                return

            self.cargar_campos(producto)

        except ValueError:
            messagebox.showwarning(
                "Dato inválido",
                "El ID debe ser un número entero."
            )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    def actualizar_producto(self):
        try:
            id_producto, nombre, precio, marca = (
                self.obtener_datos_formulario()
            )

            self.producto_modelo.id = id_producto
            self.producto_modelo.nombre = nombre
            self.producto_modelo.precio = precio
            self.producto_modelo.marca = marca

            if self.producto_modelo.buscar() is None:
                messagebox.showwarning(
                    "Producto inexistente",
                    "No existe un producto con ese ID."
                )
                return

            self.producto_modelo.actualizar()

            messagebox.showinfo(
                "Producto actualizado",
                "Los datos fueron modificados correctamente."
            )

            self.limpiar_campos()
            self.listar_productos()

        except ValueError as error:
            messagebox.showwarning(
                "Datos inválidos",
                str(error)
            )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    def eliminar_producto(self):
        id_texto = self.entrada_id.get().strip()

        if not id_texto:
            messagebox.showwarning(
                "Dato faltante",
                "Seleccioná o ingresá el ID de un producto."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            "¿Seguro que deseás eliminar este producto?"
        )

        if not confirmar:
            return

        try:
            self.producto_modelo.id = int(id_texto)

            if self.producto_modelo.buscar() is None:
                messagebox.showwarning(
                    "Producto inexistente",
                    "No existe un producto con ese ID."
                )
                return

            self.producto_modelo.eliminar()

            messagebox.showinfo(
                "Producto eliminado",
                "El producto fue eliminado correctamente."
            )

            self.limpiar_campos()
            self.listar_productos()

        except ValueError:
            messagebox.showwarning(
                "Dato inválido",
                "El ID debe ser un número entero."
            )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    def listar_productos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        try:
            productos = self.producto_modelo.listar()

            for producto in productos:
                id_producto, nombre, precio, marca = producto

                self.tabla.insert(
                    "",
                    tk.END,
                    values=(
                        id_producto,
                        nombre,
                        f"${precio:,.2f}",
                        marca
                    )
                )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    def seleccionar_producto(self, _evento):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        datos = self.tabla.item(
            seleccion[0],
            "values"
        )

        if not datos:
            return

        id_producto = datos[0]
        self.producto_modelo.id = int(id_producto)
        producto = self.producto_modelo.buscar()

        if producto is not None:
            self.cargar_campos(producto)

    def cargar_campos(self, producto):

        id_producto, nombre, precio, marca = producto

        self.limpiar_campos()

        self.entrada_id.insert(0, str(id_producto))
        self.entrada_nombre.insert(0, nombre)
        self.entrada_precio.insert(0, str(precio))
        self.entrada_marca.insert(0, marca)

        self.id_seleccionado = id_producto

    def limpiar_campos(self):
        self.entrada_id.delete(0, tk.END)
        self.entrada_nombre.delete(0, tk.END)
        self.entrada_precio.delete(0, tk.END)
        self.entrada_marca.delete(0, tk.END)

        self.id_seleccionado = None