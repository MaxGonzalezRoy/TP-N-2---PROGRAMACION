import customtkinter as ctk
class VentasView:
    def __init__(self,ventana):
        self.frame = ctk.CTkFrame(master=ventana,fg_color="blue")
        self.frame.pack(pady=20, padx=20, fill="both", expand=True)
        titulo = ctk.CTkLabel(
            master=self.frame, text="Ventas", font=("Arial", 20, "bold")
        )
        titulo.pack(pady=15)