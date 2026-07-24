import customtkinter as ctk

from View.ProductosView import ProductosView
from View.VentasView import VentasView
from View.ClientesView import ClientesView


# Configuración visual general
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class MainView:

    def __init__(self, producto_modelo):
        self.producto_modelo = producto_modelo
        self.modulos_activos = {}

        self.ventana = ctk.CTk()
        self.ventana.title("Sistema de gestión CRUD")
        self.ventana.geometry("1100x700")
        self.ventana.state("zoomed")

        self.crear_menu()

    def crear_menu(self):

        menu = ctk.CTkFrame(master=self.ventana)
        menu.pack(fill="x", padx=20, pady=15)

        titulo = ctk.CTkLabel(
            master=menu,
            text="Sistema de Gestión",
            font=("Arial", 24, "bold")
        )
        titulo.pack(side="left", padx=20, pady=15)

        boton_productos = ctk.CTkButton(
            master=menu,
            text="Productos",
            command=lambda: self.navegacion(
                "Productos",
                ProductosView
            )
        )
        boton_productos.pack(side="left", padx=10)

        boton_ventas = ctk.CTkButton(
            master=menu,
            text="Ventas",
            command=lambda: self.navegacion(
                "Ventas",
                VentasView
            )
        )
        boton_ventas.pack(side="left", padx=10)

        boton_clientes = ctk.CTkButton(
            master=menu,
            text="Clientes",
            command=lambda: self.navegacion(
                "Clientes",
                ClientesView
            )
        )
        boton_clientes.pack(side="left", padx=10)

        self.contenedor = ctk.CTkFrame(
            master=self.ventana,
            fg_color="transparent"
        )
        self.contenedor.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

    def sacar_frames(self):

        for modulo in self.modulos_activos.values():
            modulo.frame.pack_forget()

    def navegacion(self, nombre_modulo, clase_modulo):

        self.sacar_frames()

        if nombre_modulo not in self.modulos_activos:

            if nombre_modulo == "Productos":
                nuevo_modulo = clase_modulo(
                    self.contenedor,
                    self.producto_modelo
                )
            else:
                nuevo_modulo = clase_modulo(self.contenedor)

            self.modulos_activos[nombre_modulo] = nuevo_modulo

        self.modulos_activos[nombre_modulo].frame.pack(
            fill="both",
            expand=True
        )

    def iniciar(self):
        """Inicia el bucle principal de eventos."""

        self.navegacion("Productos", ProductosView)
        self.ventana.mainloop()