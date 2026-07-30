"""
Componente de seleção de turma.
"""

from collections.abc import Callable

import customtkinter as ctk

from interface.tema import COR_TEXTO
from services import TurmaService


class FiltroTurma(ctk.CTkFrame):
    """
    Componente responsável pela seleção
    da turma.
    """

    def __init__(
        self,
        master,
        on_change: Callable[[str], None] | None = None,
    ) -> None:

        super().__init__(
            master,
            fg_color="transparent",
        )

        self._service = TurmaService()
        self._on_change = on_change

        self._turmas = []

        self.grid_columnconfigure(
            1,
            weight=1,
        )

        self._criar_componentes()
        self._carregar_turmas()

    def _criar_componentes(
        self,
    ) -> None:

        titulo = ctk.CTkLabel(
            self,
            text="Turma",
            font=("Segoe UI", 14, "bold"),
            text_color=COR_TEXTO,
        )

        titulo.grid(
            row=0,
            column=0,
            padx=(0, 10),
            sticky="w",
        )

        self.combo = ctk.CTkComboBox(
            self,
            width=180,
            command=self._turma_alterada,
            state="readonly",
        )

        self.combo.grid(
            row=0,
            column=1,
            sticky="w",
        )

    def _carregar_turmas(
        self,
    ) -> None:
        """
        Carrega as turmas ativas.
        """

        turmas = self._service.listar(
            apenas_ativas=True,
        )

        self._turmas = sorted(turma.codigo for turma in turmas)

        self.combo.configure(
            values=self._turmas,
        )

        if self._turmas:

            self.combo.set(self._turmas[0])

            self._turma_alterada(self._turmas[0])

    def _turma_alterada(
        self,
        codigo: str,
    ) -> None:

        if self._on_change:

            self._on_change(
                codigo,
            )

    @property
    def turma(
        self,
    ) -> str:

        return self.combo.get()

    def atualizar(
        self,
    ) -> None:
        """
        Recarrega as turmas.
        """

        self._carregar_turmas()
