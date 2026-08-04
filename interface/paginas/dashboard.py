"""
Página inicial do sistema.
"""

from __future__ import annotations

from typing import Any
from tkinter import messagebox

import customtkinter as ctk

from controllers import ProfessorController
from controllers import RestricaoController
from controllers.lotacao_controller import LotacaoController
from services import TurmaService
from interface.componentes.dialog_diagnostico import (
    DialogDiagnostico,
)

COR_FUNDO = "#F1F5F9"
COR_CARD = "#FFFFFF"
COR_BORDA = "#CBD5E1"

COR_PRIMARIA = "#1565C0"
COR_PRIMARIA_HOVER = "#0D47A1"

COR_SUCESSO = "#16A34A"
COR_AVISO = "#F59E0B"
COR_ERRO = "#DC2626"

COR_TEXTO = "#0F172A"
COR_TEXTO_SECUNDARIO = "#475569"


class DashboardPage(ctk.CTkFrame):
    """
    Painel inicial do Mentiva Horários.
    """

    def __init__(
        self,
        master: Any,
    ) -> None:

        super().__init__(
            master,
            fg_color=COR_FUNDO,
            corner_radius=0,
        )

        self._app = master

        self._professor_controller = ProfessorController()
        self._turma_service = TurmaService()
        self._lotacao_controller = LotacaoController()
        self._restricao_controller = RestricaoController()

        self._labels_indicadores: dict[
            str,
            ctk.CTkLabel,
        ] = {}

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            1,
            weight=1,
        )

        self._construir_cabecalho()
        self._construir_conteudo()

        self._atualizar_indicadores()

    def _construir_cabecalho(
        self,
    ) -> None:
        """
        Cria o cabeçalho do Dashboard.
        """

        cabecalho = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=30,
            pady=(26, 16),
        )

        cabecalho.grid_columnconfigure(
            0,
            weight=1,
        )

        titulo = ctk.CTkLabel(
            cabecalho,
            text="Mentiva Horários",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=28,
                weight="bold",
            ),
            anchor="w",
        )

        titulo.grid(
            row=0,
            column=0,
            sticky="w",
        )

        subtitulo = ctk.CTkLabel(
            cabecalho,
            text=("Sistema Inteligente de " "Geração de Horários Escolares"),
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(
                size=15,
            ),
            anchor="w",
        )

        subtitulo.grid(
            row=1,
            column=0,
            sticky="w",
            pady=(5, 0),
        )

        botao_atualizar = ctk.CTkButton(
            cabecalho,
            text="Atualizar painel",
            width=140,
            height=38,
            fg_color="transparent",
            hover_color="#E2E8F0",
            text_color=COR_PRIMARIA,
            border_width=1,
            border_color=COR_PRIMARIA,
            command=self._atualizar_indicadores,
        )

        botao_atualizar.grid(
            row=0,
            column=1,
            rowspan=2,
            sticky="e",
        )

    def _construir_conteudo(
        self,
    ) -> None:
        """
        Cria os indicadores e ações rápidas.
        """

        conteudo = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            corner_radius=0,
        )

        conteudo.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=30,
            pady=(0, 24),
        )

        conteudo.grid_columnconfigure(
            0,
            weight=1,
        )

        self._construir_indicadores(
            conteudo,
        )

        self._construir_status_geracao(
            conteudo,
        )

        self._construir_acoes_rapidas(
            conteudo,
        )

    def _construir_indicadores(
        self,
        master: ctk.CTkFrame,
    ) -> None:
        """
        Cria os cartões com os dados gerais.
        """

        titulo = ctk.CTkLabel(
            master,
            text="Visão geral",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=18,
                weight="bold",
            ),
            anchor="w",
        )

        titulo.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 12),
        )

        frame_indicadores = ctk.CTkFrame(
            master,
            fg_color="transparent",
        )

        frame_indicadores.grid(
            row=1,
            column=0,
            sticky="ew",
        )

        for coluna in range(4):
            frame_indicadores.grid_columnconfigure(
                coluna,
                weight=1,
                uniform="indicadores",
            )

        indicadores = (
            (
                "professores",
                "Professores ativos",
                COR_PRIMARIA,
            ),
            (
                "turmas",
                "Turmas ativas",
                "#7C3AED",
            ),
            (
                "lotacoes",
                "Lotações cadastradas",
                COR_SUCESSO,
            ),
            (
                "restricoes",
                "Restrições cadastradas",
                COR_AVISO,
            ),
        )

        for coluna, (
            chave,
            titulo_card,
            cor,
        ) in enumerate(indicadores):

            self._criar_card_indicador(
                master=frame_indicadores,
                coluna=coluna,
                chave=chave,
                titulo=titulo_card,
                cor=cor,
            )

    def _criar_card_indicador(
        self,
        master: ctk.CTkFrame,
        coluna: int,
        chave: str,
        titulo: str,
        cor: str,
    ) -> None:
        """
        Cria um cartão numérico centralizado.
        """

        card = ctk.CTkFrame(
            master,
            fg_color=COR_CARD,
            corner_radius=12,
            border_width=1,
            border_color=COR_BORDA,
            height=190,
        )

        card.grid(
            row=0,
            column=coluna,
            sticky="nsew",
            padx=(
                0 if coluna == 0 else 7,
                0 if coluna == 3 else 7,
            ),
        )

        card.grid_propagate(False)

        card.grid_columnconfigure(
            1,
            weight=1,
        )

        card.grid_rowconfigure(
            0,
            weight=1,
        )

        barra = ctk.CTkFrame(
            card,
            width=6,
            fg_color=cor,
            corner_radius=3,
        )

        barra.grid(
            row=0,
            column=0,
            sticky="ns",
        )

        area_texto = ctk.CTkFrame(
            card,
            fg_color="transparent",
        )

        area_texto.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(12, 18),
            pady=18,
        )

        area_texto.grid_columnconfigure(
            0,
            weight=1,
        )

        area_texto.grid_rowconfigure(
            0,
            weight=1,
        )

        area_texto.grid_rowconfigure(
            1,
            weight=1,
        )

        label_titulo = ctk.CTkLabel(
            area_texto,
            text=titulo,
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(
                size=16,
                weight="bold",
            ),
            anchor="center",
            justify="center",
        )

        label_titulo.grid(
            row=0,
            column=0,
            sticky="sew",
            pady=(0, 8),
        )

        label_valor = ctk.CTkLabel(
            area_texto,
            text="0",
            text_color=cor,
            font=ctk.CTkFont(
                size=44,
                weight="bold",
            ),
            anchor="center",
            justify="center",
        )

        label_valor.grid(
            row=1,
            column=0,
            sticky="new",
            pady=(8, 0),
        )

        self._labels_indicadores[
            chave
        ] = label_valor

    def _construir_status_geracao(
        self,
        master: ctk.CTkFrame,
    ) -> None:
        """
        Cria o painel de situação do horário.
        """

        painel = ctk.CTkFrame(
            master,
            fg_color=COR_CARD,
            corner_radius=12,
            border_width=1,
            border_color=COR_BORDA,
        )

        painel.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(22, 0),
        )

        painel.grid_columnconfigure(
            0,
            weight=1,
        )

        titulo = ctk.CTkLabel(
            painel,
            text="Situação do horário",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=18,
                weight="bold",
            ),
            anchor="w",
        )

        titulo.grid(
            row=0,
            column=0,
            sticky="w",
            padx=22,
            pady=(20, 5),
        )

        self._label_status = ctk.CTkLabel(
            painel,
            text="Pronto para gerar o horário.",
            text_color=COR_SUCESSO,
            font=ctk.CTkFont(
                size=14,
                weight="bold",
            ),
            anchor="w",
        )

        self._label_status.grid(
            row=1,
            column=0,
            sticky="w",
            padx=22,
            pady=(3, 20),
        )

        botao_gerar = ctk.CTkButton(
            painel,
            text="Gerar novo horário",
            width=180,
            height=42,
            fg_color=COR_PRIMARIA,
            hover_color=COR_PRIMARIA_HOVER,
            command=self._gerar_horario,
        )

        botao_gerar.grid(
            row=0,
            column=1,
            rowspan=2,
            sticky="e",
            padx=22,
            pady=20,
        )

    def _construir_acoes_rapidas(
        self,
        master: ctk.CTkFrame,
    ) -> None:
        """
        Cria os atalhos para páginas importantes.
        """

        titulo = ctk.CTkLabel(
            master,
            text="Ações rápidas",
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=18,
                weight="bold",
            ),
            anchor="w",
        )

        titulo.grid(
            row=3,
            column=0,
            sticky="ew",
            pady=(22, 12),
        )

        frame_acoes = ctk.CTkFrame(
            master,
            fg_color="transparent",
        )

        frame_acoes.grid(
            row=4,
            column=0,
            sticky="ew",
        )

        for coluna in range(4):
            frame_acoes.grid_columnconfigure(
                coluna,
                weight=1,
                uniform="acoes",
            )

        acoes = (
            (
                "Lotações",
                "Distribuir as aulas dos professores.",
                self._abrir_lotacoes,
            ),
            (
                "Restrições",
                "Cadastrar a disponibilidade semanal.",
                self._abrir_restricoes,
            ),
            (
                "Visualização",
                "Consultar as grades geradas.",
                self._abrir_visualizacao,
            ),
            (
                "Exportações",
                "Gerar arquivos para impressão.",
                self._abrir_exportacoes,
            ),
        )

        for coluna, (
            titulo_acao,
            descricao,
            comando,
        ) in enumerate(acoes):

            self._criar_card_acao(
                master=frame_acoes,
                coluna=coluna,
                titulo=titulo_acao,
                descricao=descricao,
                comando=comando,
            )

    def _criar_card_acao(
        self,
        master: ctk.CTkFrame,
        coluna: int,
        titulo: str,
        descricao: str,
        comando,
    ) -> None:
        """
        Cria um cartão de ação rápida.
        """

        card = ctk.CTkFrame(
            master,
            fg_color=COR_CARD,
            corner_radius=12,
            border_width=1,
            border_color=COR_BORDA,
        )

        card.grid(
            row=0,
            column=coluna,
            sticky="nsew",
            padx=(
                0 if coluna == 0 else 7,
                0 if coluna == 3 else 7,
            ),
        )

        titulo_label = ctk.CTkLabel(
            card,
            text=titulo,
            text_color=COR_TEXTO,
            font=ctk.CTkFont(
                size=16,
                weight="bold",
            ),
            anchor="w",
        )

        titulo_label.pack(
            fill="x",
            padx=18,
            pady=(18, 6),
        )

        descricao_label = ctk.CTkLabel(
            card,
            text=descricao,
            text_color=COR_TEXTO_SECUNDARIO,
            font=ctk.CTkFont(
                size=12,
            ),
            anchor="w",
            justify="left",
            wraplength=210,
        )

        descricao_label.pack(
            fill="x",
            padx=18,
        )

        botao = ctk.CTkButton(
            card,
            text="Abrir",
            height=36,
            fg_color="transparent",
            hover_color="#E2E8F0",
            text_color=COR_PRIMARIA,
            border_width=1,
            border_color=COR_PRIMARIA,
            command=comando,
        )

        botao.pack(
            fill="x",
            padx=18,
            pady=18,
        )

    def _atualizar_indicadores(
        self,
    ) -> None:
        """
        Atualiza os números exibidos no painel.
        """

        professores = self._contar_professores()
        turmas = self._contar_turmas()
        lotacoes = self._contar_lotacoes()
        restricoes = self._contar_restricoes()

        valores = {
            "professores": professores,
            "turmas": turmas,
            "lotacoes": lotacoes,
            "restricoes": restricoes,
        }

        for chave, valor in valores.items():

            label = self._labels_indicadores.get(
                chave,
            )

            if label is not None:
                label.configure(
                    text=str(valor),
                )

    def _contar_professores(
        self,
    ) -> int:
        """
        Conta os professores ativos.
        """

        try:
            professores = self._professor_controller.listar(
                apenas_ativos=True,
            )

            return len(professores)

        except Exception:
            return 0

    def _contar_turmas(
        self,
    ) -> int:
        """
        Conta as turmas ativas.
        """

        try:
            turmas = self._turma_service.listar(
                apenas_ativas=True,
            )

            return len(turmas)

        except Exception:
            return 0

    def _contar_lotacoes(
        self,
    ) -> int:
        """
        Conta as lotações cadastradas.
        """

        try:
            return len(self._lotacao_controller.listar())

        except Exception:
            return 0

    def _contar_restricoes(
        self,
    ) -> int:
        """
        Conta somente os horários marcados
        como indisponíveis.
        """

        try:
            professores = (
                self._professor_controller.listar(
                    apenas_ativos=True,
                )
            )

            total = 0

            for professor in professores:
                professor_id = getattr(
                    professor,
                    "id",
                    None,
                )

                if professor_id is None:
                    continue

                restricoes = (
                    self._restricao_controller
                    .listar_por_professor(
                        professor_id,
                    )
                )

                total += sum(
                    1
                    for restricao in restricoes
                    if not restricao.disponivel
                )

            return total

        except Exception as erro:
            print(
                "Erro ao contar restrições:",
                erro,
            )

            return 0

    def _gerar_horario(
        self,
    ) -> None:
        """
        Gera um novo horário da escola.
        """

        if not hasattr(
            self._app,
            "gerar_novo_horario",
        ):
            messagebox.showerror(
                "Mentiva Horários",
                "O método de geração não está disponível.",
            )
            return

        self._label_status.configure(
            text="Gerando o horário...",
            text_color=COR_AVISO,
        )

        self.update_idletasks()

        try:
            grades = self._app.gerar_novo_horario()

            self._label_status.configure(
                text=("Horário gerado com sucesso: " f"{len(grades)} turma(s)."),
                text_color=COR_SUCESSO,
            )

            messagebox.showinfo(
                "Mentiva Horários",
                ("O novo horário foi gerado " "com sucesso."),
            )

        except Exception as erro:

            self._label_status.configure(
                text="Não foi possível gerar o horário.",
                text_color=COR_ERRO,
            )

            print("===== ERRO RECEBIDO =====")
            print(repr(erro))
            print("=========================")


            DialogDiagnostico(
                master=self,
                titulo="Diagnóstico de Viabilidade",
                texto=str(erro),
            )

    def _abrir_lotacoes(
        self,
    ) -> None:
        """
        Abre a página de lotações.
        """

        from interface.paginas.lotacoes import (
            LotacoesPage,
        )

        self._app.abrir_pagina(
            LotacoesPage,
        )

    def _abrir_restricoes(
        self,
    ) -> None:
        """
        Abre a página de restrições.
        """

        from interface.paginas.restricoes import (
            RestricoesPage,
        )

        self._app.abrir_pagina(
            RestricoesPage,
        )

    def _abrir_visualizacao(
        self,
    ) -> None:
        """
        Abre a página de visualização.
        """

        from interface.paginas.visualizacao import (
            VisualizacaoPage,
        )

        self._app.abrir_pagina(
            VisualizacaoPage,
        )

    def _abrir_exportacoes(
        self,
    ) -> None:
        """
        Abre a página de exportações.
        """

        from interface.paginas.exportacao import (
            ExportacaoPage,
        )

        self._app.abrir_pagina(
            ExportacaoPage,
        )
