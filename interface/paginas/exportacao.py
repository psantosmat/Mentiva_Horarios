"""
Página da Central de Exportação.
"""

from __future__ import annotations

import customtkinter as ctk
from tkinter import filedialog

from interface.componentes.card import Card
from interface.componentes.card_exportacao import CardExportacao
from interface.componentes.page_header import PageHeader
from interface.componentes.status_bar import StatusBar

from services.exportacao_service import ExportacaoService

class ExportacaoPage(ctk.CTkFrame):
    """
    Tela responsável pelas opções de exportação
    dos horários escolares.
    """

    PROFESSOR_PADRAO = "Selecione um professor"
    TURMA_PADRAO = "Selecione uma turma"

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        grades: dict | None = None,
    ) -> None:
        """
        Inicializa a página da Central de Exportação.
        """

        super().__init__(
            master,
            fg_color="transparent",
        )

        self._grades = grades or {}

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            2,
            weight=1,
        )

        self._criar_cabecalho()
        self._criar_destino()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        self._criar_cards()
        self._criar_status()
        self._carregar_comboboxes()

    def _criar_cabecalho(
        self,
    ) -> None:
        """
        Cria o cabeçalho da página.
        """

        cabecalho = PageHeader(
            self,
            titulo="Central de Exportação",
            subtitulo=(
                "Gere os arquivos de horários da escola, "
                "dos professores e das turmas."
            ),
        )

        cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=30,
            pady=(20, 12),
        )

    def _criar_destino(
        self,
    ) -> None:
        """
        Cria o cartão de seleção da pasta de destino.
        """

        card = Card(
            self,
            titulo="Pasta de destino",
            descricao=("Escolha a pasta onde os arquivos Excel " "serão gravados."),
        )

        card.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=30,
            pady=(0, 10),
        )

        area = ctk.CTkFrame(
            card,
            fg_color="transparent",
        )

        area.grid_columnconfigure(
            0,
            weight=1,
        )

        self.campo_destino = ctk.CTkEntry(
            area,
            height=32,
        )

        self.campo_destino.insert(
            0,
            "saida/excel",
        )

        self.campo_destino.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 10),
        )

        self.botao_selecionar_destino = ctk.CTkButton(
            area,
            text="Selecionar",
            width=120,
            height=38,
            command=self._selecionar_destino,
        )

        self.botao_selecionar_destino.grid(
            row=0,
            column=1,
        )

        card.adicionar_widget(
            area,
        )

    def _criar_cards(
        self,
    ) -> None:
        """
        Cria uma área rolável com os cartões de exportação.
        """

        self.conteudo_cards = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        self.conteudo_cards.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=30,
            pady=(0, 12),
        )

        for coluna in range(3):
            self.conteudo_cards.grid_columnconfigure(
                coluna,
                weight=1,
                uniform="cards",
            )

        self._criar_card_geral(
            self.conteudo_cards,
            linha=0,
            coluna=0,
        )

        self._criar_card_professor(
            self.conteudo_cards,
            linha=0,
            coluna=1,
        )

        self._criar_card_professores(
            self.conteudo_cards,
            linha=0,
            coluna=2,
        )

        self._criar_card_turma(
            self.conteudo_cards,
            linha=1,
            coluna=0,
        )

        
        self._criar_card_tudo(
            self.conteudo_cards,
            linha=1,
            coluna=2,
        )
    def _criar_card_geral(
        self,
        master: ctk.CTkBaseClass,
        linha: int,
        coluna: int,
    ) -> None:
        """
        Cria o card de exportação do horário geral.
        """

        self.card_geral = CardExportacao(
            master,
            titulo="Horário geral",
            descricao=("Gera a grade completa da escola " "em um único arquivo Excel."),
            comando=self._exportar_geral,
        )

        self.card_geral.grid(
            row=linha,
            column=coluna,
            padx=5,
            pady=5,
            sticky="new",
        )

    def _criar_card_professor(
        self,
        master: ctk.CTkBaseClass,
        linha: int,
        coluna: int,
    ) -> None:
        """
        Cria o card de exportação individual
        por professor.
        """

        def criar_combo(
            card: ctk.CTkBaseClass,
        ) -> ctk.CTkComboBox:
            combo = ctk.CTkComboBox(
                card,
                values=[
                    self.PROFESSOR_PADRAO,
                ],
                state="readonly",
            )

            combo.set(
                self.PROFESSOR_PADRAO,
            )

            return combo

        self.card_professor = CardExportacao(
            master,
            titulo="Horário por professor",
            descricao=("Selecione um professor para gerar " "seu horário individual."),
            comando=self._exportar_professor,
            texto_botao="Exportar professor",
            criar_widget_selecao=criar_combo,
        )

        self.card_professor.grid(
            row=linha,
            column=coluna,
            padx=5,
            pady=5,
            sticky="new",
        )

        widget = self.card_professor.widget_selecao

        if not isinstance(widget, ctk.CTkComboBox):
            raise TypeError("O seletor de professor deve ser um CTkComboBox.")

        self.combo_professor = widget

    def _criar_card_professores(
        self,
        master: ctk.CTkBaseClass,
        linha: int,
        coluna: int,
    ) -> None:
        """
        Cria o card de exportação de todos
        os professores.
        """

        self.card_professores = CardExportacao(
            master,
            titulo="Todos os professores",
            descricao=(
                "Gera um arquivo individual para " "cada professor encontrado na grade."
            ),
            comando=self._exportar_todos_professores,
            texto_botao="Exportar todos",
        )

        self.card_professores.grid(
            row=linha,
            column=coluna,
            padx=5,
            pady=5,
            sticky="new",
        )

    def _criar_card_turma(
        self,
        master: ctk.CTkBaseClass,
        linha: int,
        coluna: int,
    ) -> None:
        """
        Cria o card de exportação individual
        por turma.
        """

        def criar_combo(
            card: ctk.CTkBaseClass,
        ) -> ctk.CTkComboBox:
            combo = ctk.CTkComboBox(
                card,
                values=[
                    self.TURMA_PADRAO,
                ],
                state="readonly",
            )

            combo.set(
                self.TURMA_PADRAO,
            )

            return combo

        self.card_turma = CardExportacao(
            master,
            titulo="Horário por turma",
            descricao=("Selecione uma turma para gerar " "seu horário individual."),
            comando=self._exportar_turma,
            texto_botao="Exportar turma",
            criar_widget_selecao=criar_combo,
        )

        self.card_turma.grid(
            row=linha,
            column=coluna,
            padx=5,
            pady=5,
            sticky="new",
        )

        widget = self.card_turma.widget_selecao

        if not isinstance(widget, ctk.CTkComboBox):
            raise TypeError("O seletor de turma deve ser um CTkComboBox.")

        self.combo_turma = widget

    

    def _criar_card_tudo(
        self,
        master: ctk.CTkBaseClass,
        linha: int,
        coluna: int,
    ) -> None:
        """
        Cria o card de exportação completa.
        """

        self.card_tudo = CardExportacao(
            master,
            titulo="Exportação completa",
            descricao=(
                "Gera o horário geral, os horários dos "
                "professores e os horários das turmas."
            ),
            comando=self._exportar_tudo,
            texto_botao="Exportar tudo",
        )

        self.card_tudo.grid(
            row=linha,
            column=coluna,
            padx=5,
            pady=5,
            sticky="new",
        )

    def _criar_status(
        self,
    ) -> None:
        """
        Cria a área de status da página.
        """

        rodape = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        rodape.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=30,
            pady=(0, 25),
        )

        rodape.grid_columnconfigure(
            0,
            weight=1,
        )

        self.status = StatusBar(
            rodape,
            mensagem_inicial="Aguardando uma exportação.",
        )

        self.status.grid(
            row=0,
            column=0,
            sticky="ew",
        )

        self.botao_abrir_pasta = ctk.CTkButton(
            rodape,
            text="Abrir pasta",
            width=120,
            height=42,
            state="disabled",
            command=self._abrir_pasta,
        )

        self.botao_abrir_pasta.grid(
            row=0,
            column=1,
            padx=(15, 0),
            sticky="e",
        )

    def _carregar_comboboxes(
        self,
    ) -> None:
        """
        Carrega automaticamente os professores
        e turmas encontrados na grade.
        """

        if not self._grades:
            return

        turmas = sorted(
            self._grades.keys()
        )

        self.combo_turma.configure(
            values=[
                self.TURMA_PADRAO,
                *turmas,
            ]
        )

        self.combo_turma.set(
            self.TURMA_PADRAO
        )

        professores = set()

        for grade in self._grades.values():

            for dia in grade.values():

                for professor in dia.values():

                    if (
                        professor
                        and professor != "-"
                    ):
                        professores.add(
                            professor
                        )

        professores = sorted(
            professores
        )

        self.combo_professor.configure(
            values=[
                self.PROFESSOR_PADRAO,
                *professores,
            ]
        )

        self.combo_professor.set(
            self.PROFESSOR_PADRAO
        )

    def _selecionar_destino(
        self,
    ) -> None:
        """
        Abre a janela para seleção da pasta de destino.
        """

        pasta = filedialog.askdirectory(
            title="Selecione a pasta de destino",
        )

        if not pasta:
            return

        self.campo_destino.delete(
            0,
            "end",
        )

        self.campo_destino.insert(
            0,
            pasta,
        )

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        self.status.limpar(
            mensagem="Pasta de destino atualizada.",
        )

    def _exportar_geral(
        self,
    ) -> None:
        """
        Exporta o horário geral da escola.
        """

        self.status.iniciar(
            "Exportando horário geral..."
        )

        self.update_idletasks()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        resultado = self._service.exportar_geral()

        if resultado.sucesso:
            self.status.limpar(
                mensagem=resultado.mensagem,
            )

            self.botao_abrir_pasta.configure(
                state="normal",
            )

        else:
            self.status.limpar(
                mensagem=f"Erro: {resultado.mensagem}",
            )

    def _exportar_professor(
        self,
    ) -> None:
        """
        Exporta o horário do professor selecionado.
        """

        professor = self.combo_professor.get()

        if professor == self.PROFESSOR_PADRAO:
            self.status.erro(
                "Selecione um professor."
            )
            return

        self.status.iniciar(
            f"Exportando horário de {professor}..."
        )

        self.update_idletasks()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        resultado = self._service.exportar_professor(
            professor
        )

        if resultado.sucesso:
            self.status.limpar(
                mensagem=resultado.mensagem,
            )

            self.botao_abrir_pasta.configure(
                state="normal",
            )

        else:
            self.status.limpar(
                mensagem=f"Erro: {resultado.mensagem}",
            )

    def _abrir_pasta(
        self,
    ) -> None:
        """
        Abre a pasta de destino das exportações.
        """

        import subprocess
        from pathlib import Path

        pasta = Path(
            self.campo_destino.get()
        ).expanduser()

        pasta.mkdir(
            parents=True,
            exist_ok=True,
        )

        try:
            caminho_windows = subprocess.check_output(
                [
                    "wslpath",
                    "-w",
                    str(pasta.resolve()),
                ],
                text=True,
            ).strip()

            subprocess.run(
                [
                    "explorer.exe",
                    caminho_windows,
                ],
                check=False,
            )

        except Exception as erro:
            self.status.erro(
                f"Não foi possível abrir a pasta: {erro}"
            )

    def _exportar_turma(
        self,
    ) -> None:
        """
        Exporta o horário da turma selecionada.
        """

        turma = self.combo_turma.get()

        if turma == self.TURMA_PADRAO:
            self.status.erro(
                "Selecione uma turma."
            )
            return

        self.status.iniciar(
            f"Exportando horário da turma {turma}..."
        )

        self.update_idletasks()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        resultado = self._service.exportar_turma(
            turma
        )

        if resultado.sucesso:
            self.status.limpar(
                mensagem=resultado.mensagem,
            )

            self.botao_abrir_pasta.configure(
                state="normal",
            )

        else:
            self.status.limpar(
                mensagem=f"Erro: {resultado.mensagem}",
            )

    def _exportar_todos_professores(
        self,
    ) -> None:
        """
        Exporta os horários de todos os professores.
        """

        self.status.iniciar(
            "Exportando horários de todos os professores..."
        )

        self.update_idletasks()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        resultado = self._service.exportar_professores()

        if resultado.sucesso:
            self.status.limpar(
                mensagem=resultado.mensagem,
            )

            self.botao_abrir_pasta.configure(
                state="normal",
            )

        else:
            self.status.limpar(
                mensagem=f"Erro: {resultado.mensagem}",
            )

    def _exportar_todas_turmas(
        self,
    ) -> None:
        """
        Exporta os horários de todas as turmas.
        """

        self.status.iniciar(
            "Exportando horários de todas as turmas..."
        )

        self.update_idletasks()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        resultado = self._service.exportar_turmas()

        if resultado.sucesso:
            self.status.limpar(
                mensagem=resultado.mensagem,
            )

            self.botao_abrir_pasta.configure(
                state="normal",
            )

        else:
            self.status.limpar(
                mensagem=f"Erro: {resultado.mensagem}",
            )

    def _exportar_tudo(
        self,
    ) -> None:
        """
        Exporta todos os relatórios do sistema.
        """

        self.status.iniciar(
            "Exportando todos os relatórios..."
        )

        self.update_idletasks()

        self._service = ExportacaoService(
            grades=self._grades,
            destino=self.campo_destino.get(),
        )

        resultado = self._service.exportar_tudo()

        if resultado.sucesso:
            self.status.limpar(
                mensagem=resultado.mensagem,
            )

            self.botao_abrir_pasta.configure(
                state="normal",
            )

        else:
            self.status.limpar(
                mensagem=f"Erro: {resultado.mensagem}",
            )

    def _mostrar_funcionalidade_pendente(
        self,
        funcionalidade: str,
    ) -> None:
        """
        Exibe uma mensagem enquanto a integração
        com o serviço não está implementada.
        """

        self.status.limpar(
            mensagem=(
                f"{funcionalidade}: integração será " "realizada na próxima etapa."
            ),
        )
