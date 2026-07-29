"""
Componente de card padrão do Mentiva Horários.
"""

import customtkinter as ctk


class Card(ctk.CTkFrame):
    """
    Card visual reutilizável para organizar conteúdos nas páginas.
    """

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        titulo: str | None = None,
        descricao: str | None = None,
        *,
        largura: int | None = None,
        altura: int | None = None,
    ) -> None:
        """
        Inicializa o card.

        Args:
            master: Componente pai.
            titulo: Título opcional do card.
            descricao: Descrição opcional exibida abaixo do título.
            largura: Largura opcional do card.
            altura: Altura opcional do card.
        """

        configuracoes: dict[str, object] = {
            "fg_color": ("#FFFFFF", "#1F2937"),
            "corner_radius": 14,
            "border_width": 1,
            "border_color": ("#E5E7EB", "#374151"),
        }

        if largura is not None:
            configuracoes["width"] = largura

        if altura is not None:
            configuracoes["height"] = altura

        super().__init__(
            master,
            **configuracoes,
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self._conteudo = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        self._conteudo.grid(
            row=99,
            column=0,
            sticky="nsew",
            padx=14,
            pady=(0, 8),
        )

        self._conteudo.grid_columnconfigure(
            0,
            weight=1,
        )

        self._linha_widget = 0

        self._linha_conteudo = 0

        if titulo is not None:
            self._criar_titulo(titulo)

        if descricao is not None:
            self._criar_descricao(descricao)

    def _criar_titulo(
        self,
        titulo: str,
    ) -> None:
        """
        Cria o título do card.
        """

        titulo_label = ctk.CTkLabel(
            self,
            text=titulo,
            font=("Segoe UI", 18, "bold"),
            anchor="w",
        )

        titulo_label.grid(
            row=self._linha_conteudo,
            column=0,
            padx=14,
            pady=(10, 2),
            sticky="ew",
        )

        self._linha_conteudo += 1

    def _criar_descricao(
        self,
        descricao: str,
    ) -> None:
        """
        Cria a descrição do card.
        """

        descricao_label = ctk.CTkLabel(
            self,
            text=descricao,
            font=("Segoe UI", 13),
            text_color=("gray40", "gray70"),
            justify="left",
            anchor="w",
            wraplength=420,
        )

        descricao_label.grid(
            row=self._linha_conteudo,
            column=0,
            padx=14,
            pady=(0, 4),
            sticky="ew",
        )

        self._linha_conteudo += 1

    @property
    def proxima_linha(self) -> int:
        """
        Retorna a próxima linha disponível dentro do card.
        """

        return self._linha_conteudo

    def adicionar_widget(
        self,
        widget: ctk.CTkBaseClass,
        *,
        padx: int | tuple[int, int] = 0,
        pady: int | tuple[int, int] = (0, 10),
        sticky: str = "ew",
    ) -> None:
        """
        Adiciona um widget na área de conteúdo do card.
        """

        widget.grid(
            in_=self._conteudo,
            row=self._linha_widget,
            column=0,
            padx=padx,
            pady=pady,
            sticky=sticky,
        )

        self._linha_widget += 1