"""
Componente genérico de tabela.
"""

import customtkinter as ctk

from .coluna import Coluna
from .linha import Linha


class Tabela(ctk.CTkFrame):
    """
    Componente reutilizável de tabela.
    """

    ALTURA_CABECALHO = 34
    ALTURA_LINHA = 32

    def __init__(
        self,
        master,
        colunas: list[Coluna],
        linhas: list[Linha] | None = None,
        **kwargs,
    ) -> None:

        super().__init__(
            master,
            **kwargs,
        )

        self._colunas = colunas
        self._linhas = linhas or []

        self._criar_componentes()

    def _criar_componentes(
        self,
    ) -> None:

        self.grid_rowconfigure(
            1,
            weight=1,
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self._frame_cabecalho = ctk.CTkFrame(
            self,
            corner_radius=0,
        )

        self._frame_cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
        )

        self._frame_dados = ctk.CTkScrollableFrame(
            self,
            corner_radius=0,
        )

        self._frame_dados.grid(
            row=1,
            column=0,
            sticky="nsew",
        )

        self._desenhar()

    def definir_linhas(
        self,
        linhas: list[Linha],
    ) -> None:

        self._linhas = linhas

        self._desenhar()

    def limpar(
        self,
    ) -> None:

        self.definir_linhas([])

    def _desenhar(
        self,
    ) -> None:

        for widget in self._frame_cabecalho.winfo_children():
            widget.destroy()

        for widget in self._frame_dados.winfo_children():
            widget.destroy()

        self._desenhar_cabecalho()

        self._desenhar_linhas()

    def _desenhar_cabecalho(
        self,
    ) -> None:

        for coluna, info in enumerate(self._colunas):

            self._frame_cabecalho.grid_columnconfigure(
                coluna,
                weight=1 if info.expansivel else 0,
            )

            label = ctk.CTkLabel(
                self._frame_cabecalho,
                text=info.titulo,
                width=info.largura,
                anchor="center",
                font=(
                    "Segoe UI",
                    13,
                    "bold",
                ),
            )

            label.grid(
                row=0,
                column=coluna,
                padx=2,
                pady=4,
                sticky="ew",
            )

    def _desenhar_linhas(
        self,
    ) -> None:

        for indice, linha in enumerate(self._linhas):

            for coluna, info in enumerate(self._colunas):

                valor = linha.valor(info.campo)

                label = ctk.CTkLabel(
                    self._frame_dados,
                    text=str(valor),
                    width=info.largura,
                    anchor="center",
                )

                label.grid(
                    row=indice,
                    column=coluna,
                    padx=2,
                    pady=2,
                    sticky="ew",
                )
