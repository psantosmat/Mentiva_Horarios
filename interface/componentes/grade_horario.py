"""
Componente para exibição de grades de horário.
"""

import customtkinter as ctk

DIAS = (
    "SEG",
    "TER",
    "QUA",
    "QUI",
    "SEX",
)


class GradeHorario(ctk.CTkFrame):
    """
    Exibe uma grade semanal de horários.
    """

    def __init__(
        self,
        master,
    ):

        super().__init__(
            master,
            fg_color="transparent",
        )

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

        self._linhas = {}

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

            for coluna, dia in enumerate(DIAS, start=1):

                celula = ctk.CTkLabel(
                    self,
                    text="",
                    height=42,
                    corner_radius=6,
                    fg_color="#ECECEC",
                    justify="center",
                    wraplength=120,
                )

                celula.grid(
                    row=aula,
                    column=coluna,
                    padx=2,
                    pady=2,
                    sticky="nsew",
                )

                self._linhas[aula][dia] = celula

    def _criar_cabecalho(self):

        vazio = ctk.CTkLabel(
            self,
            text="",
        )

        vazio.grid(
            row=0,
            column=0,
        )

        for coluna, dia in enumerate(DIAS, start=1):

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

    def exibir(
        self,
        grade: dict,
    ) -> None:
        """
        Atualiza a grade exibida.
        """

        for aula in range(1, 8):

            for dia in DIAS:

                professor = ""

                if dia in grade and aula in grade[dia]:
                    professor = grade[dia][aula]

                self._linhas[aula][dia].configure(
                    text=professor,
                )
