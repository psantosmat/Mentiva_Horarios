"""
Componente para exibição de grades de horário.
"""

from collections.abc import Callable

import customtkinter as ctk

DIAS = (
    "SEG",
    "TER",
    "QUA",
    "QUI",
    "SEX",
)

COR_CELULA = "#ECECEC"
COR_SELECIONADA = "#F4C542"
COR_TEXTO_SELECIONADA = "#1F1F1F"


class GradeHorario(ctk.CTkFrame):
    """
    Exibe uma grade semanal de horários.

    Pode receber uma função de callback para tratar
    o clique em uma célula da grade.
    """

    def __init__(
        self,
        master,
        on_click: Callable[[str, int, str], None] | None = None,
    ):

        super().__init__(
            master,
            fg_color="transparent",
        )

        self._on_click = on_click
        self._celula_selecionada: tuple[str, int] | None = None

        self.grid_columnconfigure(
            0,
            weight=0,
        )

        for coluna in range(1, 6):
            self.grid_columnconfigure(
                coluna,
                weight=1,
                uniform="dias",
            )

        self._criar_cabecalho()

        self._linhas: dict[
            int,
            dict[str, ctk.CTkLabel],
        ] = {}

        for aula in range(1, 8):

            lbl = ctk.CTkLabel(
                self,
                text=f"{aula}ª",
                width=60,
                font=("Segoe UI", 13, "bold"),
            )

            lbl.grid(
                row=aula,
                column=0,
                padx=2,
                pady=2,
                sticky="nsew",
            )

            self._linhas[aula] = {}

            for coluna, dia in enumerate(
                DIAS,
                start=1,
            ):

                celula = ctk.CTkLabel(
                    self,
                    text="",
                    height=42,
                    corner_radius=6,
                    fg_color=COR_CELULA,
                    justify="center",
                    wraplength=120,
                    cursor="hand2",
                )

                celula.grid(
                    row=aula,
                    column=coluna,
                    padx=2,
                    pady=2,
                    sticky="nsew",
                )

                celula.bind(
                    "<Button-1>",
                    lambda evento, dia_clicado=dia, aula_clicada=aula: self._clicar_celula(
                        dia_clicado,
                        aula_clicada,
                    ),
                )

                self._linhas[aula][dia] = celula

    def _criar_cabecalho(
        self,
    ) -> None:
        """
        Cria o cabeçalho da grade.
        """

        vazio = ctk.CTkLabel(
            self,
            text="",
        )

        vazio.grid(
            row=0,
            column=0,
        )

        for coluna, dia in enumerate(
            DIAS,
            start=1,
        ):

            lbl = ctk.CTkLabel(
                self,
                text=dia,
                height=34,
                corner_radius=6,
                font=("Segoe UI", 13, "bold"),
                fg_color="#2F6FB6",
                text_color="white",
            )

            lbl.grid(
                row=0,
                column=coluna,
                padx=2,
                pady=2,
                sticky="nsew",
            )

    def _clicar_celula(
        self,
        dia: str,
        aula: int,
    ) -> None:
        """
        Informa à página qual célula foi clicada.
        """

        if self._on_click is None:
            return

        texto_atual = self._linhas[aula][dia].cget(
            "text",
        )

        self._on_click(
            dia,
            aula,
            texto_atual,
        )

    def selecionar_celula(
        self,
        dia: str,
        aula: int,
    ) -> None:
        """
        Destaca visualmente uma célula da grade.
        """

        self.limpar_selecao()

        if aula not in self._linhas:
            return

        if dia not in self._linhas[aula]:
            return

        self._celula_selecionada = (
            dia,
            aula,
        )

        self._linhas[aula][dia].configure(
            fg_color=COR_SELECIONADA,
            text_color=COR_TEXTO_SELECIONADA,
        )

    def limpar_selecao(
        self,
    ) -> None:
        """
        Remove o destaque da célula selecionada.
        """

        if self._celula_selecionada is None:
            return

        dia, aula = self._celula_selecionada

        if aula in self._linhas and dia in self._linhas[aula]:
            self._linhas[aula][dia].configure(
                fg_color=COR_CELULA,
                text_color=(
                    "black",
                    "white",
                ),
            )

        self._celula_selecionada = None

    def exibir(
        self,
        grade: dict,
    ) -> None:
        """
        Atualiza a grade exibida.
        """

        self.limpar_selecao()

        for aula in range(1, 8):

            for dia in DIAS:

                texto = ""

                if dia in grade and aula in grade[dia]:
                    texto = grade[dia][aula]

                self._linhas[aula][dia].configure(
                    text=texto,
                    fg_color=COR_CELULA,
                    text_color=(
                        "black",
                        "white",
                    ),
                )
