"""
Menu lateral.
"""

import customtkinter as ctk

from interface.tema import COR_MENU
from interface.tema import COR_TEXTO


class MenuLateral(ctk.CTkFrame):

    def __init__(
        self,
        master,
    ):

        super().__init__(
            master,
            width=240,
            fg_color=COR_MENU,
            corner_radius=0,
        )

        self.grid_propagate(False)

        titulo = ctk.CTkLabel(
            self,
            text="MENTIVA",
            font=(
                "Segoe UI",
                22,
                "bold",
            ),
            text_color=COR_TEXTO,
        )

        titulo.pack(
            pady=(30, 40),
        )

        botoes = [
            "Dashboard",
            "Professores",
            "Turmas",
            "Componentes",
            "Atribuições",
            "Lotações",
            "Disponibilidades",
            "Restrições",
            "Horários",
            "Visualização",
            "Consultas",
            "Exportações",
            "Configurações",
        ]

        self.botoes = {}

        for texto in botoes:

            botao = ctk.CTkButton(
                self,
                text=texto,
                width=190,
            )

            botao.pack(
                pady=6,
            )

            self.botoes[texto] = botao
