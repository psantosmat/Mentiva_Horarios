"""
Componente de cabeçalho das páginas do Mentiva Horários.
"""

from collections.abc import Callable

import customtkinter as ctk


class PageHeader(ctk.CTkFrame):
    """
    Cabeçalho padrão utilizado nas páginas do sistema.
    """

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        titulo: str,
        subtitulo: str,
        texto_botao: str | None = None,
        comando_botao: Callable[[], None] | None = None,
    ) -> None:
        """
        Inicializa o cabeçalho da página.

        Args:
            master: Componente pai.
            titulo: Título principal da página.
            subtitulo: Texto complementar exibido abaixo do título.
            texto_botao: Texto do botão de ação opcional.
            comando_botao: Função executada pelo botão de ação.
        """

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

        if texto_botao is not None and comando_botao is not None:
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
                padx=(20, 0),
                sticky="e",
            )
