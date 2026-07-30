"""
Janela para edição manual de uma aula.
"""

from collections.abc import Callable

import customtkinter as ctk


class EditarAulaDialog(ctk.CTkToplevel):
    """
    Janela de edição de uma aula.
    """

    def __init__(
        self,
        master,
        turma: str,
        dia: str,
        aula: int,
        professor_atual: str,
        professores: list[str],
        on_salvar: Callable[[str], None] | None = None,
    ):

        super().__init__(master)

        self._on_salvar = on_salvar

        self.title("Editar Aula")

        self.geometry("430x340")

        self.resizable(
            False,
            False,
        )

        self.transient(master)

        self.after(
            100,
            self.grab_set,
)

        ctk.CTkLabel(
            self,
            text="Editar Aula",
            font=("Segoe UI", 20, "bold"),
        ).pack(
            pady=(20, 15),
        )

        info = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        info.pack(
            fill="x",
            padx=25,
        )

        self._linha(info, "Turma:", turma)
        self._linha(info, "Dia:", dia)
        self._linha(info, "Aula:", f"{aula}ª")

        ctk.CTkLabel(
            self,
            text="Professor atual",
            anchor="w",
        ).pack(
            fill="x",
            padx=25,
            pady=(18, 3),
        )

        ctk.CTkLabel(
            self,
            text=professor_atual or "Sem professor",
            anchor="w",
            font=("Segoe UI", 13, "bold"),
        ).pack(
            fill="x",
            padx=25,
        )

        ctk.CTkLabel(
            self,
            text="Novo professor",
            anchor="w",
        ).pack(
            fill="x",
            padx=25,
            pady=(18, 5),
        )

        self.combo = ctk.CTkComboBox(
            self,
            values=professores,
            state="readonly",
            width=320,
        )

        self.combo.pack()

        if professor_atual in professores:
            self.combo.set(
                professor_atual,
            )
        elif professores:
            self.combo.set(
                professores[0],
            )

        botoes = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        botoes.pack(
            pady=25,
        )

        ctk.CTkButton(
            botoes,
            text="Cancelar",
            command=self.destroy,
            width=120,
        ).grid(
            row=0,
            column=0,
            padx=8,
        )

        ctk.CTkButton(
            botoes,
            text="Salvar",
            command=self._salvar,
            width=120,
        ).grid(
            row=0,
            column=1,
            padx=8,
        )

    def _linha(
        self,
        master,
        titulo: str,
        valor: str,
    ) -> None:

        linha = ctk.CTkFrame(
            master,
            fg_color="transparent",
        )

        linha.pack(
            fill="x",
            pady=2,
        )

        ctk.CTkLabel(
            linha,
            text=titulo,
            width=70,
            anchor="w",
        ).pack(
            side="left",
        )

        ctk.CTkLabel(
            linha,
            text=valor,
            anchor="w",
        ).pack(
            side="left",
        )

    def _salvar(
        self,
    ) -> None:

        if self._on_salvar is not None:

            self._on_salvar(
                self.combo.get(),
            )

        self.destroy()
