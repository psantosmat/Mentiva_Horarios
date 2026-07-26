"""
Janela principal do Mentiva Horários.

Responsável por:
- configurar a interface gráfica;
- exibir o menu lateral;
- controlar a navegação entre as páginas;
- manter a área principal de conteúdo.
"""

from collections.abc import Callable

import customtkinter as ctk

from interface.paginas.dashboard import DashboardPage
from interface.paginas.turmas import TurmasPage
from interface.paginas.restricoes import RestricoesPage

class MentivaApp(ctk.CTk):
    """
    Aplicação principal do Mentiva Horários.
    """

    COR_PRINCIPAL = "#1D4ED8"
    COR_PRINCIPAL_HOVER = "#1E40AF"
    COR_MENU = "#0F172A"
    COR_MENU_HOVER = "#1E293B"
    COR_FUNDO_CLARO = "#F1F5F9"
    COR_FUNDO_ESCURO = "#111827"
    COR_TEXTO_MENU = "#F8FAFC"
    COR_TEXTO_SECUNDARIO = "#94A3B8"

    def __init__(self):
        super().__init__()

        self.title("Mentiva Horários")
        self.geometry("1280x760")
        self.minsize(1050, 650)

        self.geometry("1100x700+100+100")
        self.update_idletasks()
        self.deiconify()
        self.lift()
        self.focus_force()
        self.attributes("-topmost", True)

        self.after(
            1500,
            lambda: self.attributes("-topmost", False),
        )

        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        self._pagina_atual: ctk.CTkFrame | None = None
        self._botoes_menu: dict[str, ctk.CTkButton] = {}

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        
        self._criar_menu_lateral()
        self._criar_area_principal()
        self.exibir_dashboard()

    def _criar_menu_lateral(self) -> None:
        """
        Cria o menu lateral da aplicação.
        """

        self.menu_lateral = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=self.COR_MENU,
        )

        self.menu_lateral.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        self.menu_lateral.grid_propagate(False)
        self.menu_lateral.grid_columnconfigure(0, weight=1)
        self.menu_lateral.grid_rowconfigure(20, weight=1)

        bloco_marca = ctk.CTkFrame(
            self.menu_lateral,
            fg_color="transparent",
        )

        bloco_marca.grid(
            row=0,
            column=0,
            padx=18,
            pady=(24, 28),
            sticky="ew",
        )

        titulo = ctk.CTkLabel(
            bloco_marca,
            text="Mentiva",
            font=("Segoe UI", 24, "bold"),
            text_color=self.COR_TEXTO_MENU,
            anchor="w",
        )

        titulo.pack(
            fill="x",
        )

        subtitulo = ctk.CTkLabel(
            bloco_marca,
            text="Horários Escolares",
            font=("Segoe UI", 13),
            text_color=self.COR_TEXTO_SECUNDARIO,
            anchor="w",
        )

        subtitulo.pack(
            fill="x",
            pady=(2, 0),
        )

        self._criar_botao_menu(
            linha=1,
            chave="dashboard",
            texto="Dashboard",
            comando=self.exibir_dashboard,
        )

        self._criar_botao_menu(
            linha=2,
            chave="professores",
            texto="Professores",
            comando=self.exibir_professores,
        )

        self._criar_botao_menu(
            linha=3,
            chave="turmas",
            texto="Turmas",
            comando=self.exibir_turmas,
        )

        self._criar_botao_menu(
            linha=4,
            chave="componentes",
            texto="Componentes",
            comando=lambda: self._exibir_pagina_em_breve(
                "Componentes"
            ),
        )

        self._criar_botao_menu(
            linha=5,
            chave="lotacoes",
            texto="Lotações",
            comando=lambda: self._exibir_pagina_em_breve(
                "Lotações"
            ),
        )

        self._criar_botao_menu(
            linha=6,
            chave="restricoes",
            texto="Restrições",
            comando=self.exibir_restricoes,
        )

        self._criar_botao_menu(
            linha=7,
            chave="gerar_horario",
            texto="Gerar Horário",
            comando=lambda: self._exibir_pagina_em_breve(
                "Gerar Horário"
            ),
        )

        self._criar_botao_menu(
            linha=8,
            chave="relatorios",
            texto="Relatórios",
            comando=lambda: self._exibir_pagina_em_breve(
                "Relatórios"
            ),
        )

        rodape = ctk.CTkFrame(
            self.menu_lateral,
            fg_color="transparent",
        )

        rodape.grid(
            row=21,
            column=0,
            padx=18,
            pady=20,
            sticky="sew",
        )

        versao = ctk.CTkLabel(
            rodape,
            text="Mentiva Horários",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COR_TEXTO_MENU,
            anchor="w",
        )

        versao.pack(
            fill="x",
        )

        descricao_versao = ctk.CTkLabel(
            rodape,
            text="Versão de desenvolvimento",
            font=("Segoe UI", 11),
            text_color=self.COR_TEXTO_SECUNDARIO,
            anchor="w",
        )

        descricao_versao.pack(
            fill="x",
            pady=(2, 0),
        )

    def _criar_botao_menu(
        self,
        linha: int,
        chave: str,
        texto: str,
        comando: Callable[[], None],
    ) -> None:
        """
        Cria e registra um botão do menu lateral.
        """

        botao = ctk.CTkButton(
            self.menu_lateral,
            text=texto,
            command=comando,
            height=44,
            corner_radius=8,
            anchor="w",
            font=("Segoe UI", 14),
            fg_color="transparent",
            hover_color=self.COR_MENU_HOVER,
            text_color=self.COR_TEXTO_MENU,
        )

        botao.grid(
            row=linha,
            column=0,
            padx=14,
            pady=4,
            sticky="ew",
        )

        self._botoes_menu[chave] = botao

    def _criar_area_principal(self) -> None:
        """
        Cria a área utilizada para exibir as páginas.
        """

        self.area_principal = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color=(
                self.COR_FUNDO_CLARO,
                self.COR_FUNDO_ESCURO,
            ),
        )

        self.area_principal.grid(
            row=0,
            column=1,
            sticky="nsew",
        )

        self.area_principal.grid_columnconfigure(
            0,
            weight=1,
        )

        self.area_principal.grid_rowconfigure(
            0,
            weight=1,
        )

    def _trocar_pagina(
        self,
        pagina: ctk.CTkFrame,
        chave_menu: str | None = None,
    ) -> None:
        """
        Remove a página atual e exibe a nova página.
        """

        if self._pagina_atual is not None:
            self._pagina_atual.destroy()

        self._pagina_atual = pagina

        self._pagina_atual.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        self._marcar_botao_ativo(
            chave_menu
        )

    def _marcar_botao_ativo(
        self,
        chave_ativa: str | None,
    ) -> None:
        """
        Atualiza a aparência do item ativo no menu.
        """

        for chave, botao in self._botoes_menu.items():
            if chave == chave_ativa:
                botao.configure(
                    fg_color=self.COR_PRINCIPAL,
                    hover_color=self.COR_PRINCIPAL_HOVER,
                    font=("Segoe UI", 14, "bold"),
                )
            else:
                botao.configure(
                    fg_color="transparent",
                    hover_color=self.COR_MENU_HOVER,
                    font=("Segoe UI", 14),
                )

    def exibir_dashboard(self) -> None:
        """
        Exibe a página inicial.
        """

        pagina = DashboardPage(
            self.area_principal
        )

        self._trocar_pagina(
            pagina,
            "dashboard",
        )

    def exibir_professores(self) -> None:
        """
        Exibe a página de professores.
        """
        print("CLIQUE EM PROFESSORES")
        try:
            from interface.paginas.professores import ProfessoresPage

            pagina = ProfessoresPage(
                self.area_principal
            )

        except Exception:
            import traceback

            traceback.print_exc()
            raise

        self._trocar_pagina(
            pagina,
            "professores",
        )

    def exibir_turmas(self) -> None:
        """
        Exibe a página de turmas.
        """

        try:
            pagina = TurmasPage(
                self.area_principal,
            )

        except Exception:
            import traceback

            traceback.print_exc()
            raise

        self._trocar_pagina(
            pagina,
            "turmas",
        )

    def exibir_restricoes(self) -> None:
        pagina = RestricoesPage(
            self.area_principal
        )

        self._trocar_pagina(
            pagina,
            "restricoes",
        )
    def exibir_restricoes(self):

        pagina = RestricoesPage(self.area_principal)

        self._trocar_pagina(
            pagina,
            "restricoes",
        )

    def _exibir_pagina_em_breve(
        self,
        titulo: str,
    ) -> None:
        """
        Exibe uma página provisória para módulos futuros.
        """

        pagina = PaginaEmBreve(
            self.area_principal,
            titulo=titulo,
            descricao=(
                f"O módulo {titulo} será disponibilizado "
                "em uma próxima etapa."
            ),
        )

        self._trocar_pagina(
            pagina,
            None,
        )


class PaginaEmBreve(ctk.CTkFrame):
    """
    Página provisória utilizada nos módulos ainda não implementados.
    """

    def __init__(self):
        super().__init__()

        print(__file__)

        self.title("Mentiva Horários")
        self.geometry("1280x760")
        self.minsize(1050, 650)

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            0,
            weight=1,
        )

        container = ctk.CTkFrame(
            self,
            width=620,
            height=280,
        )

        container.grid(
            row=0,
            column=0,
            padx=40,
            pady=40,
        )

        container.grid_propagate(False)
        container.grid_columnconfigure(
            0,
            weight=1,
        )

        titulo_label = ctk.CTkLabel(
            container,
            text=titulo,
            font=("Segoe UI", 28, "bold"),
        )

        titulo_label.grid(
            row=0,
            column=0,
            padx=30,
            pady=(55, 12),
        )

        descricao_label = ctk.CTkLabel(
            container,
            text=descricao,
            font=("Segoe UI", 15),
            text_color=("gray40", "gray70"),
            wraplength=500,
            justify="center",
        )

        descricao_label.grid(
            row=1,
            column=0,
            padx=30,
            pady=(0, 20),
        )


def iniciar_aplicacao() -> None:
    """
    Cria e inicia a aplicação gráfica.
    """

    app = MentivaApp()
    app.mainloop()


if __name__ == "__main__":
    app = MentivaApp()
    app.mainloop()
