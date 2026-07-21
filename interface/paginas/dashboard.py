"""
Página inicial do sistema.
"""

import customtkinter as ctk


class DashboardPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        titulo = ctk.CTkLabel(
            self,
            text="Mentiva Horários",
            font=("Segoe UI", 28, "bold"),
        )

        titulo.pack(
            pady=(40, 10)
        )

        subtitulo = ctk.CTkLabel(
            self,
            text="Sistema Inteligente de Geração de Horários Escolares",
            font=("Segoe UI", 16),
        )

        subtitulo.pack()