"""
Card especializado para as opções de exportação.
"""

from collections.abc import Callable

import customtkinter as ctk

from interface.componentes.card import Card


class CardExportacao(Card):
    """
    Card reutilizável para representar uma opção de exportação.
    """

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        titulo: str,
        descricao: str,
        comando: Callable[[], None],
        *,
        texto_botao: str = "Exportar",
        altura: int | None = None,
        criar_widget_selecao: (
            Callable[[ctk.CTkBaseClass], ctk.CTkBaseClass] | None
        ) = None,
    ) -> None:
        """
        Inicializa o card de exportação.

        Args:
            master: Componente pai.
            titulo: Título da opção de exportação.
            descricao: Descrição exibida no card.
            comando: Função executada pelo botão.
            texto_botao: Texto exibido no botão.
            altura: Altura opcional do card.
            criar_widget_selecao: Função responsável por criar
                um campo de seleção dentro do card.
        """

        super().__init__(
            master,
            titulo=titulo,
            descricao=descricao,
            altura=altura,
        )

        self.widget_selecao: ctk.CTkBaseClass | None = None

        if criar_widget_selecao is not None:
            self.widget_selecao = criar_widget_selecao(self)

            self.adicionar_widget(
                self.widget_selecao,
                pady=(0, 6),
            )

        self._botao = ctk.CTkButton(
            self,
            text=texto_botao,
            command=comando,
            height=34,
            font=("Segoe UI", 13, "bold"),
        )

        self.adicionar_widget(
            self._botao,
            pady=(0, 6),
        )

    def definir_habilitado(
        self,
        habilitado: bool,
    ) -> None:
        """
        Habilita ou desabilita o botão de exportação.
        """

        estado = "normal" if habilitado else "disabled"

        self._botao.configure(
            state=estado,
        )

    def definir_texto_botao(
        self,
        texto: str,
    ) -> None:
        """
        Atualiza o texto exibido no botão.
        """

        self._botao.configure(
            text=texto,
        )
