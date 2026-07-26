"""
Janela principal do Mentiva Horários.
"""

import customtkinter as ctk

from interface.componentes.menu_lateral import MenuLateral
from interface.paginas.consultas import ConsultasPage
from interface.paginas.dashboard import DashboardPage
from interface.paginas.professores import ProfessoresPage
from interface.paginas.restricoes import RestricoesPage
from interface.paginas.turmas import TurmasPage
from interface.tema import COR_FUNDO
from interface.tema import configurar_tema


class MentivaApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        configurar_tema()

        self.title("Mentiva Horários")

        self.geometry("1400x850")

        self.minsize(
            1200,
            700,
        )

        self.configure(
            fg_color=COR_FUNDO,
        )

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

        self._configurar_menu()

    def _configurar_menu(self):
        """
        Liga os botões do menu às páginas.
        """

        self.menu.botoes["Dashboard"].configure(
            command=lambda: self.abrir_pagina(DashboardPage)
        )

        self.menu.botoes["Professores"].configure(
            command=lambda: self.abrir_pagina(ProfessoresPage)
        )

        self.menu.botoes["Turmas"].configure(
            command=lambda: self.abrir_pagina(TurmasPage)
        )

        self.menu.botoes["Restrições"].configure(
            command=lambda: self.abrir_pagina(RestricoesPage)
        )

        self.menu.botoes["Consultas"].configure(
            command=lambda: self.abrir_pagina(ConsultasPage)
        )

    def abrir_pagina(
        self,
        pagina,
    ):
        """
        Fecha a página atual e abre a página selecionada.
        """

        self.area.destroy()

        self.area = pagina(
            self,
        )

        self.area.grid(
            row=0,
            column=1,
            sticky="nsew",
        )


def main():

    app = MentivaApp()

    app.mainloop()


if __name__ == "__main__":
    main()
