"""
Página de consultas.
"""

import customtkinter as ctk


class ConsultasPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        titulo = ctk.CTkLabel(
            self,
            text="Mentiva Consultas",
            font=("Segoe UI", 24, "bold"),
        )

        titulo.pack(pady=(30, 10))

        descricao = ctk.CTkLabel(
            self,
            text="Módulo em desenvolvimento.",
        )

        descricao.pack(pady=10)
