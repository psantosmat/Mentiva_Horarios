"""
Componente de status do Mentiva Horários.
"""

import customtkinter as ctk


class StatusBar(ctk.CTkFrame):
    """
    Exibe mensagens de status e progresso nas páginas do sistema.
    """

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        mensagem_inicial: str = "Pronto.",
    ) -> None:
        """
        Inicializa a barra de status.

        Args:
            master: Componente pai.
            mensagem_inicial: Mensagem exibida ao iniciar.
        """

        super().__init__(
            master,
            fg_color=("gray92", "gray18"),
            corner_radius=12,
            border_width=1,
            border_color=("gray82", "gray28"),
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self._mensagem = ctk.CTkLabel(
            self,
            text=mensagem_inicial,
            font=("Segoe UI", 13),
            text_color=("gray35", "gray70"),
            anchor="w",
        )

        self._mensagem.grid(
            row=0,
            column=0,
            padx=16,
            pady=(12, 6),
            sticky="ew",
        )

        self._progresso = ctk.CTkProgressBar(
            self,
            height=8,
        )

        self._progresso.grid(
            row=1,
            column=0,
            padx=16,
            pady=(0, 12),
            sticky="ew",
        )

        self._progresso.set(0)

    def definir_mensagem(
        self,
        mensagem: str,
    ) -> None:
        """
        Atualiza a mensagem exibida.
        """

        self._mensagem.configure(
            text=mensagem,
        )

    def definir_progresso(
        self,
        valor: float,
    ) -> None:
        """
        Atualiza o progresso entre 0 e 1.
        """

        valor_normalizado = max(
            0.0,
            min(1.0, valor),
        )

        self._progresso.stop()
        self._progresso.set(valor_normalizado)

    def iniciar(
        self,
        mensagem: str = "Processando...",
    ) -> None:
        """
        Inicia o modo de progresso indeterminado.
        """

        self.definir_mensagem(mensagem)
        self._progresso.configure(
            mode="indeterminate",
        )
        self._progresso.start()

    def concluir(
        self,
        mensagem: str = "Operação concluída com sucesso.",
    ) -> None:
        """
        Finaliza o progresso com sucesso.
        """

        self._progresso.stop()
        self._progresso.configure(
            mode="determinate",
        )
        self._progresso.set(1)
        self.definir_mensagem(mensagem)

    def falhar(
        self,
        mensagem: str = "Não foi possível concluir a operação.",
    ) -> None:
        """
        Finaliza o progresso após uma falha.
        """

        self._progresso.stop()
        self._progresso.configure(
            mode="determinate",
        )
        self._progresso.set(0)
        self.definir_mensagem(mensagem)

    def limpar(
        self,
        mensagem: str = "Pronto.",
    ) -> None:
        """
        Retorna a barra ao estado inicial.
        """

        self._progresso.stop()
        self._progresso.configure(
            mode="determinate",
        )
        self._progresso.set(0)
        self.definir_mensagem(mensagem)

