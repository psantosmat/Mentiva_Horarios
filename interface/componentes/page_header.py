"""
Componente de cabeçalho das páginas do Mentiva Horários.
"""

from collections.abc import Callable

import customtkinter as ctk


class PageHeader(ctk.CTkFrame):
    """
    Cabeçalho padrão utilizado em todas as páginas do sistema.
    """

    def __init__(
        self,
        master,
        titulo: str,
        subtitulo: str,
        texto_botao: str | None = None,
        comando_botao: Callable | None = None,
    ):
        super().__init__(
            master,
            fg_color="transparent",
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        esquerda = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        esquerda.grid(
            row=0,
            column=0,
            sticky="w",
        )

        titulo_label = ctk.CTkLabel(
            esquerda,
            text=titulo,
            font=("Segoe UI", 30, "bold"),
        )

        titulo_label.pack(
            anchor="w",
        )

        subtitulo_label = ctk.CTkLabel(
            esquerda,
            text=subtitulo,
            font=("Segoe UI", 15),
            text_color=("gray40", "gray70"),
        )

        subtitulo_label.pack(
            anchor="w",
            pady=(2, 0),
        )

        if texto_botao and comando_botao:

            botao = ctk.CTkButton(
                self,
                text=texto_botao,
                command=comando_botao,
                width=170,
                height=42,
                font=("Segoe UI", 14, "bold"),
            )

            botao.grid(
                row=0,
                column=1,
                sticky="e",
            )