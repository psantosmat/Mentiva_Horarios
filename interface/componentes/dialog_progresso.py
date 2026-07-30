"""
Janela de progresso.
"""

import customtkinter as ctk


class DialogProgresso(ctk.CTkToplevel):
    """
    Exibe uma janela de progresso
    durante operações demoradas.
    """

    def __init__(
        self,
        master,
        titulo: str,
        mensagem: str,
    ) -> None:

        super().__init__(master)

        self.title(titulo)

        self.geometry("420x170")

        self.resizable(False, False)

        self.grab_set()

        self.transient(master)

        self.label = ctk.CTkLabel(
            self,
            text=mensagem,
            font=("Segoe UI", 16),
        )

        self.label.pack(
            pady=(30, 15),
        )

        self.progress = ctk.CTkProgressBar(
            self,
            mode="indeterminate",
            width=280,
        )

        self.progress.pack()

        self.progress.start()
