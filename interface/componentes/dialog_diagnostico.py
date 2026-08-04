"""
Janela de diagnóstico de viabilidade.
"""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

COR_FUNDO = "#F8FAFC"
COR_CARD = "#FFFFFF"
COR_BORDA = "#CBD5E1"

COR_PRIMARIA = "#1565C0"
COR_PRIMARIA_HOVER = "#0D47A1"

COR_ERRO = "#DC2626"
COR_TEXTO = "#0F172A"
COR_TEXTO_SECUNDARIO = "#475569"


class DialogDiagnostico(ctk.CTkToplevel):
    """
    Exibe um relatório detalhado quando
    a geração do horário não é viável.
    """

    def __init__(
        self,
        master: Any,
        titulo: str,
        texto: str,
    ) -> None:
        super().__init__(master)

        self._texto = texto

        self.title(titulo)

        self.geometry("820x560")

        self.minsize(
            680,
            460,
        )

        self.configure(
            fg_color=COR_FUNDO,
        )

        self.transient(master)

        self.protocol(
            "WM_DELETE_WINDOW",
            self._fechar,
        )

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            1,
            weight=1,
        )

        self._construir_cabecalho(
            titulo,
        )

        self._construir_conteudo()

        self._construir_rodape()

        self.after(
            100,
            self._preparar_janela,
        )

    def _construir_cabecalho(
        self,
        titulo: str,
    ) -> None:
        """
        Cria o cabeçalho do diálogo.
        """

        cabecalho = ctk.CTkFrame(
            self,
            fg_color=COR_CARD,
            corner_radius=0,
        )

        cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
        )

        cabecalho.grid_columnconfigure(
            1,
            weight=1,
        )

        indicador = ctk.CTkLabel(
            cabecalho,
            text="!",
            width=46,
            height=46,
            fg_color=COR_ERRO,
            text_color="#FFFFFF",
            corner_radius=23,
            font=ctk.CTkFont(
                size=24,
                weight="bold",
            ),
        )

        indicador.grid(
            row=0,
            column=0,
            rowspan=2,
            padx=(22, 14),
            pady=20,
        )

        label_titulo = ctk.CTkLabel(
            cabecalho,
            text=titulo,
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=22,
                weight="bold",
            ),
            anchor="w",
        )

        label_titulo.grid(
            row=0,
            column=1,
            sticky="sw",
            padx=(0, 22),
            pady=(18, 3),
        )

        subtitulo = ctk.CTkLabel(
            cabecalho,
            text=(
                "O horário não pôde ser gerado. "
                "Revise os problemas apresentados abaixo."
            ),
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(
                size=13,
            ),
            anchor="w",
        )

        subtitulo.grid(
            row=1,
            column=1,
            sticky="nw",
            padx=(0, 22),
            pady=(0, 18),
        )

    def _construir_conteudo(
        self,
    ) -> None:
        """
        Cria a área rolável do relatório.
        """

        painel = ctk.CTkFrame(
            self,
            fg_color=COR_CARD,
            corner_radius=12,
            border_width=1,
            border_color=COR_BORDA,
        )

        painel.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=22,
            pady=18,
        )

        painel.grid_columnconfigure(
            0,
            weight=1,
        )

        painel.grid_rowconfigure(
            0,
            weight=1,
        )

        self._caixa_texto = ctk.CTkTextbox(
            painel,
            fg_color=COR_CARD,
            text_color=COR_TEXTO,
            border_width=0,
            corner_radius=10,
            font=ctk.CTkFont(
                family="Segoe UI",
                size=14,
            ),
            wrap="word",
        )

        self._caixa_texto.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=12,
            pady=12,
        )

        self._caixa_texto.insert(
            "1.0",
            self._texto,
        )

        self._caixa_texto.configure(
            state="disabled",
        )

    def _construir_rodape(
        self,
    ) -> None:
        """
        Cria os botões do diálogo.
        """

        rodape = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        rodape.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=22,
            pady=(0, 20),
        )

        rodape.grid_columnconfigure(
            1,
            weight=1,
        )

        botao_copiar = ctk.CTkButton(
            rodape,
            text="Copiar relatório",
            width=150,
            height=40,
            fg_color="transparent",
            hover_color="#E2E8F0",
            text_color=COR_PRIMARIA,
            border_width=1,
            border_color=COR_PRIMARIA,
            command=self._copiar_relatorio,
        )

        botao_copiar.grid(
            row=0,
            column=0,
            sticky="w",
        )

        botao_fechar = ctk.CTkButton(
            rodape,
            text="Fechar",
            width=120,
            height=40,
            fg_color=COR_PRIMARIA,
            hover_color=COR_PRIMARIA_HOVER,
            command=self._fechar,
        )

        botao_fechar.grid(
            row=0,
            column=2,
            sticky="e",
        )

    def _copiar_relatorio(
        self,
    ) -> None:
        """
        Copia o relatório para a área
        de transferência.
        """

        self.clipboard_clear()

        self.clipboard_append(
            self._texto,
        )

        self.update()

    def _preparar_janela(
        self,
    ) -> None:
        """
        Centraliza e exibe a janela.
        """

        self.update_idletasks()

        largura = self.winfo_width()
        altura = self.winfo_height()

        largura_master = self.master.winfo_width()
        altura_master = self.master.winfo_height()

        x_master = self.master.winfo_rootx()
        y_master = self.master.winfo_rooty()

        x = x_master + (largura_master - largura) // 2

        y = y_master + (altura_master - altura) // 2

        self.geometry(f"{largura}x{altura}+{x}+{y}")

        self.deiconify()
        self.lift()
        self.focus_force()

        try:
            self.grab_set()
        except Exception:
            pass

    def _fechar(
        self,
    ) -> None:
        """
        Fecha o diálogo.
        """

        try:
            self.grab_release()
        except Exception:
            pass

        self.destroy()
