"""
Janela principal do Mentiva Horários.
"""

import customtkinter as ctk

from application.gerar_horario import gerar_escola
from interface.componentes.menu_lateral import MenuLateral
from interface.paginas.consultas import ConsultasPage
from interface.paginas.dashboard import DashboardPage
from interface.paginas.exportacao import ExportacaoPage
from interface.paginas.lotacoes import LotacoesPage
from interface.paginas.professores import ProfessoresPage
from interface.paginas.restricoes import RestricoesPage
from interface.paginas.turmas import TurmasPage
from interface.paginas.visualizacao import VisualizacaoPage
from interface.tema import COR_FUNDO
from interface.tema import configurar_tema


class MentivaApp(ctk.CTk):

    def __init__(
        self,
    ):

        super().__init__()

        print("PASSOU 1")

        configurar_tema()

        print("PASSOU 2")

        self.title("Mentiva Horários")

        self.geometry("1400x850")

        print("PASSOU 3")

        self.update_idletasks()

        self.deiconify()
        self.lift()

        self.after(
            200,
            self._forcar_janela_visivel,
        )

        self.minsize(
            1200,
            700,
        )

        self.configure(
            fg_color=COR_FUNDO,
        )

        # Horário atualmente gerado pelo sistema.
        self.grades_atuais: dict = {}

        self.grid_columnconfigure(
            1,
            weight=1,
        )

        self.grid_rowconfigure(
            0,
            weight=1,
        )

        self.menu = MenuLateral(
            self,
        )

        self.menu.grid(
            row=0,
            column=0,
            sticky="ns",
        )

        self.area = DashboardPage(
            self,
        )

        self.area.grid(
            row=0,
            column=1,
            sticky="nsew",
        )

        print("PASSOU 4")

        self._configurar_menu()

    def _configurar_menu(
        self,
    ) -> None:
        """
        Liga os botões do menu às páginas.
        """

        self.menu.botoes["Dashboard"].configure(
            command=lambda: self.abrir_pagina(
                DashboardPage,
            )
        )

        self.menu.botoes["Professores"].configure(
            command=lambda: self.abrir_pagina(
                ProfessoresPage,
            )
        )

        self.menu.botoes["Turmas"].configure(
            command=lambda: self.abrir_pagina(
                TurmasPage,
            )
        )

        self.menu.botoes["Lotações"].configure(
            command=lambda: self.abrir_pagina(
                LotacoesPage,
            )
        )

        print("Botão Lotações configurado:", self.menu.botoes["Lotações"].cget("state"))

        self.menu.botoes["Restrições"].configure(
            command=lambda: self.abrir_pagina(
                RestricoesPage,
            )
        )

        self.menu.botoes["Visualização"].configure(
            command=lambda: self.abrir_pagina(
                VisualizacaoPage,
            )
        )

        self.menu.botoes["Consultas"].configure(
            command=lambda: self.abrir_pagina(
                ConsultasPage,
            )
        )

        self.menu.botoes["Exportações"].configure(
            command=lambda: self.abrir_pagina(
                ExportacaoPage,
            )
        )

    def _forcar_janela_visivel(
        self,
    ) -> None:
        """
        Garante que a janela principal fique
        visível e em primeiro plano.
        """

        self.deiconify()
        self.lift()
        self.focus_force()

        self.attributes(
            "-topmost",
            True,
        )

        self.after(
            500,
            lambda: self.attributes(
                "-topmost",
                False,
            ),
        )

    def gerar_novo_horario(
        self,
    ) -> dict:
        """
        Gera novamente os horários utilizando
        os dados atuais cadastrados no sistema.
        """

        print("Gerando novo horário...")

        novas_grades = gerar_escola()

        # Mantém o mesmo dicionário compartilhado
        # entre Visualização e Exportação.
        self.grades_atuais.clear()

        self.grades_atuais.update(
            novas_grades,
        )

        print(
            "Novo horário gerado com sucesso: "
            f"{len(self.grades_atuais)} "
            "grade(s)."
        )

        return self.grades_atuais

    def abrir_visualizacao(
        self,
    ) -> None:
        """
        Abre a página de visualização utilizando
        as grades atualmente armazenadas.
        """

        self.abrir_pagina(
            VisualizacaoPage,
        )

    def abrir_pagina(
        self,
        pagina,
    ) -> None:
        """
        Fecha a página atual e abre
        a página selecionada.
        """

        if pagina in (
            ExportacaoPage,
            VisualizacaoPage,
        ):

            print(f"Abrindo página: " f"{pagina.__name__}.")

            if not self.grades_atuais:

                try:
                    novas_grades = gerar_escola()

                    self.grades_atuais.clear()

                    self.grades_atuais.update(
                        novas_grades,
                    )

                    print(
                        "Geração concluída: " f"{len(self.grades_atuais)} " "grade(s)."
                    )

                except Exception as erro:
                    print(f"{type(erro).__name__}: " f"{erro}")

                    return

            else:
                print("Grades já armazenadas: " f"{len(self.grades_atuais)}")

            if pagina is VisualizacaoPage:

                nova_area = VisualizacaoPage(
                    self,
                    grades=self.grades_atuais,
                    on_gerar_novo=(self.gerar_novo_horario),
                )

            else:

                nova_area = ExportacaoPage(
                    self,
                    grades=self.grades_atuais,
                )

        else:

            nova_area = pagina(
                self,
            )

        self.area.destroy()

        self.area = nova_area

        self.area.grid(
            row=0,
            column=1,
            sticky="nsew",
        )


def main() -> None:

    app = MentivaApp()

    app.mainloop()


if __name__ == "__main__":
    main()
