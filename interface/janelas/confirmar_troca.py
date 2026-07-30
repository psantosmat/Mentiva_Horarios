"""
Janela de confirmação da troca de aulas.
"""

from collections.abc import Callable

import customtkinter as ctk

from modelos import AulaSelecionada


class ConfirmarTrocaDialog(ctk.CTkToplevel):
    """
    Exibe os dados das duas aulas antes
    de confirmar a troca.
    """

    def __init__(
        self,
        master,
        aula_origem: AulaSelecionada,
        aula_destino: AulaSelecionada,
        on_confirmar: Callable[[], None],
        on_cancelar: Callable[[], None] | None = None,
    ) -> None:

        super().__init__(master)

        self._on_confirmar = on_confirmar
        self._on_cancelar = on_cancelar

        self.title("Confirmar Troca")
        self.geometry("460x520")
        self.resizable(False, False)

        self.transient(master)

        self.protocol(
            "WM_DELETE_WINDOW",
            self._cancelar,
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self._criar_interface(
            aula_origem,
            aula_destino,
        )

        self.after(
            100,
            self.grab_set,
        )

        self.after(
            120,
            self._centralizar,
        )

    def _criar_interface(
        self,
        aula_origem: AulaSelecionada,
        aula_destino: AulaSelecionada,
    ) -> None:
        """
        Monta os elementos visuais da janela.
        """

        titulo = ctk.CTkLabel(
            self,
            text="Trocar estas aulas?",
            font=("Segoe UI", 22, "bold"),
        )

        titulo.grid(
            row=0,
            column=0,
            padx=25,
            pady=(25, 15),
        )

        origem = self._criar_bloco_aula(
            titulo="Aula de origem",
            aula=aula_origem,
        )

        origem.grid(
            row=1,
            column=0,
            padx=25,
            pady=5,
            sticky="ew",
        )

        seta = ctk.CTkLabel(
            self,
            text="⇅",
            font=("Segoe UI", 28, "bold"),
        )

        seta.grid(
            row=2,
            column=0,
            pady=8,
        )

        destino = self._criar_bloco_aula(
            titulo="Aula de destino",
            aula=aula_destino,
        )

        destino.grid(
            row=3,
            column=0,
            padx=25,
            pady=5,
            sticky="ew",
        )

        aviso = ctk.CTkLabel(
            self,
            text=(
                "Os professores serão invertidos entre "
                "as duas posições selecionadas."
            ),
            font=("Segoe UI", 12),
            wraplength=380,
            justify="center",
        )

        aviso.grid(
            row=4,
            column=0,
            padx=25,
            pady=(15, 8),
        )

        botoes = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        botoes.grid(
            row=5,
            column=0,
            padx=25,
            pady=(10, 25),
        )

        botao_cancelar = ctk.CTkButton(
            botoes,
            text="Cancelar",
            width=140,
            fg_color="#6B7280",
            hover_color="#4B5563",
            command=self._cancelar,
        )

        botao_cancelar.grid(
            row=0,
            column=0,
            padx=8,
        )

        botao_confirmar = ctk.CTkButton(
            botoes,
            text="Confirmar Troca",
            width=160,
            command=self._confirmar,
        )

        botao_confirmar.grid(
            row=0,
            column=1,
            padx=8,
        )

    def _criar_bloco_aula(
        self,
        titulo: str,
        aula: AulaSelecionada,
    ) -> ctk.CTkFrame:
        """
        Cria um quadro com os dados da aula.
        """

        quadro = ctk.CTkFrame(
            self,
            corner_radius=10,
        )

        quadro.grid_columnconfigure(
            0,
            weight=1,
        )

        label_titulo = ctk.CTkLabel(
            quadro,
            text=titulo,
            font=("Segoe UI", 15, "bold"),
        )

        label_titulo.grid(
            row=0,
            column=0,
            padx=15,
            pady=(12, 6),
        )

        texto = (
            f"Turma: {aula.turma}\n"
            f"Dia: {aula.dia}\n"
            f"Aula: {aula.aula}ª\n"
            f"Professor: {aula.professor}"
        )

        label_dados = ctk.CTkLabel(
            quadro,
            text=texto,
            font=("Segoe UI", 13),
            justify="left",
        )

        label_dados.grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 14),
            sticky="w",
        )

        return quadro

    def _confirmar(
        self,
    ) -> None:
        """
        Confirma a troca e fecha a janela.
        """

        try:
            self.grab_release()
        except Exception:
            pass

        self.destroy()
        self._on_confirmar()

    def _cancelar(
        self,
    ) -> None:
        """
        Cancela a operação e fecha a janela.
        """

        try:
            self.grab_release()
        except Exception:
            pass

        self.destroy()

        if self._on_cancelar is not None:
            self._on_cancelar()

    def _centralizar(
        self,
    ) -> None:
        """
        Centraliza a janela em relação
        à janela principal.
        """

        self.update_idletasks()

        largura = self.winfo_width()
        altura = self.winfo_height()

        master = self.master

        x = master.winfo_rootx() + master.winfo_width() // 2 - largura // 2

        y = master.winfo_rooty() + master.winfo_height() // 2 - altura // 2

        self.geometry(f"{largura}x{altura}+{x}+{y}")
