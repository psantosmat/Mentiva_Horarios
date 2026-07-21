"""
Janela principal do Mentiva Horários.
"""

import customtkinter as ctk

from interface.componentes.menu_lateral import MenuLateral
from interface.paginas.dashboard import DashboardPage
from interface.tema import COR_FUNDO
from interface.tema import configurar_tema


class MentivaApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        configurar_tema()

        self.title(
            "Mentiva Horários"
        )

        self.geometry(
            "1400x850"
        )

        self.minsize(
            1200,
            700,
        )

        self.configure(
            fg_color=COR_FUNDO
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


def main():

    app = MentivaApp()

    app.mainloop()


if __name__ == "__main__":
    main()