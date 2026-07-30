"""
Página do painel de lotações.
"""

from tkinter import messagebox

import customtkinter as ctk

from controllers.lotacao_controller import (
    LotacaoController,
)
from interface.tema import COR_FUNDO
from interface.tema import COR_TEXTO
from services import ProfessorService
from services import TurmaService

from interface.componentes.dialog_progresso import (
    DialogProgresso,
)

class LotacoesPage(ctk.CTkFrame):
    """
    Página responsável pela manutenção das
    lotações dos professores por turma.
    """

    CARGA_TURMA = 35

    def __init__(
        self,
        master,
    ) -> None:

        super().__init__(
            master,
            fg_color=COR_FUNDO,
            corner_radius=0,
        )

        self._controller = LotacaoController()
        self._turma_service = TurmaService()
        self._professor_service = ProfessorService()

        self._turmas: list[str] = []
        self._professores: list[str] = []

        self._professores_originais: set[str] = set()

        self._linhas: dict[
            str,
            dict[str, object],
        ] = {}

        self._modo_visualizacao = ctk.StringVar(value="turma")

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        self.grid_rowconfigure(
            2,
            weight=1,
        )

        self._carregar_dados_base()
        self._criar_cabecalho()
        self._criar_filtros()
        self._criar_conteudo()
        self._criar_rodape()

        if self._turmas:
            self._selecionar_primeira_turma()

    def _carregar_dados_base(
        self,
    ) -> None:
        """
        Carrega turmas e professores ativos.
        """

        turmas = self._turma_service.listar(
            apenas_ativas=True,
        )

        professores = self._professor_service.listar(
            apenas_ativos=True,
        )

        self._turmas = sorted(turma.codigo for turma in turmas)

        self._professores = sorted(professor.nome for professor in professores)

    def _criar_cabecalho(
        self,
    ) -> None:
        """
        Cria o cabeçalho da página.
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
            pady=(30, 16),
        )

        titulo = ctk.CTkLabel(
            cabecalho,
            text="Painel de Lotações",
            font=(
                "Segoe UI",
                28,
                "bold",
            ),
            text_color=COR_TEXTO,
            anchor="w",
        )

        titulo.pack(
            anchor="w",
        )

        descricao = ctk.CTkLabel(
            cabecalho,
            text=("Gerencie a quantidade de aulas " "dos professores em cada turma."),
            font=(
                "Segoe UI",
                14,
            ),
            text_color=COR_TEXTO,
            anchor="w",
        )

        descricao.pack(
            anchor="w",
            pady=(6, 0),
        )

    def _criar_filtros(
        self,
    ) -> None:
        """
        Cria a seleção de turma e professor.
        """

        filtros = ctk.CTkFrame(
            self,
            corner_radius=10,
        )

        filtros.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=30,
            pady=(0, 14),
        )

        filtros.grid_columnconfigure(
            4,
            weight=1,
        )

        modo = ctk.CTkFrame(
            filtros,
            fg_color="transparent",
        )

        modo.grid(
            row=0,
            column=0,
            columnspan=6,
            sticky="w",
            padx=20,
            pady=(12, 4),
        )

        ctk.CTkLabel(
            modo,
            text="Visualizar por:",
            font=(
                "Segoe UI",
                13,
                "bold",
            ),
        ).pack(
            side="left",
            padx=(0, 12),
        )

        ctk.CTkRadioButton(
            modo,
            text="Turma",
            variable=self._modo_visualizacao,
            value="turma",
            command=self._alterar_modo,
        ).pack(
            side="left",
            padx=6,
        )

        ctk.CTkRadioButton(
            modo,
            text="Professor",
            variable=self._modo_visualizacao,
            value="professor",
            command=self._alterar_modo,
        ).pack(
            side="left",
            padx=6,
        )

        self.label_turma = ctk.CTkLabel(
            filtros,
            text="Turma",
            font=(
                "Segoe UI",
                13,
                "bold",
            ),
        )

        self.label_turma.grid(
            row=1,
            column=0,
            padx=(20, 8),
            pady=16,
        )

        self.combo_turma = ctk.CTkComboBox(
            filtros,
            values=self._turmas,
            width=120,
            state="readonly",
            command=self._turma_alterada,
        )

        self.combo_turma.grid(
            row=1,
            column=1,
            padx=(0, 24),
            pady=16,
        )

        self.label_adicionar_professor = ctk.CTkLabel(
            filtros,
            text="Adicionar professor",
            font=(
                "Segoe UI",
                13,
                "bold",
            ),
        )

        self.label_adicionar_professor.grid(
            row=1,
            column=2,
            padx=(0, 8),
            pady=16,
        )

        self.combo_professor = ctk.CTkComboBox(
            filtros,
            values=self._professores,
            width=240,
            state="readonly",
            command=self._professor_alterado,
        )

        self.combo_professor.grid(
            row=1,
            column=3,
            padx=(0, 10),
            pady=16,
        )

        self.botao_adicionar = ctk.CTkButton(
            filtros,
            text="Adicionar",
            width=110,
            command=self._adicionar_professor,
        )

        self.botao_adicionar.grid(
            row=1,
            column=5,
            padx=(10, 20),
            pady=16,
        )

    def _criar_conteudo(
        self,
    ) -> None:
        """
        Cria a tabela editável de lotações.
        """

        self.frame_conteudo = ctk.CTkFrame(
            self,
            corner_radius=10,
        )

        self.frame_conteudo.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=30,
            pady=(0, 14),
        )

        self.frame_conteudo.grid_columnconfigure(
            0,
            weight=1,
        )

        self.frame_conteudo.grid_rowconfigure(
            1,
            weight=1,
        )

        cabecalho = ctk.CTkFrame(
            self.frame_conteudo,
            corner_radius=6,
        )

        cabecalho.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=14,
            pady=(14, 6),
        )

        cabecalho.grid_columnconfigure(
            0,
            weight=1,
        )

        professor = ctk.CTkLabel(
            cabecalho,
            text="Professor",
            font=(
                "Segoe UI",
                13,
                "bold",
            ),
            anchor="w",
        )

        professor.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=14,
            pady=10,
        )

        aulas = ctk.CTkLabel(
            cabecalho,
            text="Aulas",
            width=100,
            font=(
                "Segoe UI",
                13,
                "bold",
            ),
        )

        aulas.grid(
            row=0,
            column=1,
            padx=8,
            pady=10,
        )

        acao = ctk.CTkLabel(
            cabecalho,
            text="Ação",
            width=100,
            font=(
                "Segoe UI",
                13,
                "bold",
            ),
        )

        acao.grid(
            row=0,
            column=2,
            padx=8,
            pady=10,
        )

        self.frame_linhas = ctk.CTkScrollableFrame(
            self.frame_conteudo,
            corner_radius=6,
        )

        self.frame_linhas.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=14,
            pady=(0, 14),
        )

        self.frame_linhas.grid_columnconfigure(
            0,
            weight=1,
        )

        self.frame_professor = ctk.CTkFrame(
            self.frame_conteudo,
            corner_radius=6,
        )

        self.frame_professor.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=14,
            pady=(0, 14),
        )

        self.frame_professor.grid_remove()

    def _criar_rodape(
        self,
    ) -> None:
        """
        Cria o total e os botões da página.
        """

        rodape = ctk.CTkFrame(
            self,
            corner_radius=10,
        )

        rodape.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=30,
            pady=(0, 30),
        )

        rodape.grid_columnconfigure(
            1,
            weight=1,
        )

        self.label_total = ctk.CTkLabel(
            rodape,
            text="Total: 0 / 35 aulas",
            font=(
                "Segoe UI",
                15,
                "bold",
            ),
        )

        self.label_total.grid(
            row=0,
            column=0,
            padx=20,
            pady=16,
            sticky="w",
        )

        botao_recarregar = ctk.CTkButton(
            rodape,
            text="Cancelar alterações",
            width=150,
            fg_color="gray40",
            hover_color="gray30",
            command=self._recarregar_turma,
        )

        botao_recarregar.grid(
            row=0,
            column=2,
            padx=(10, 6),
            pady=16,
        )

        botao_salvar = ctk.CTkButton(
            rodape,
            text="Salvar lotações",
            width=150,
            command=self._salvar,
        )

        botao_salvar.grid(
            row=0,
            column=3,
            padx=(6, 20),
            pady=16,
        )

    def _selecionar_primeira_turma(
        self,
    ) -> None:
        """
        Seleciona a primeira turma disponível.
        """

        turma = self._turmas[0]

        self.combo_turma.set(turma)
        self._carregar_lotacoes(turma)

        if self._professores:
            self.combo_professor.set(self._professores[0])

    def _turma_alterada(
        self,
        turma: str,
    ) -> None:
        """
        Recarrega a tela quando a turma muda.
        """

        self._carregar_lotacoes(turma)

    def _professor_alterado(
    self,
    professor: str,
) -> None:
        """
        Atualiza a consulta quando
        o professor é alterado.
        """

        if (
            self._modo_visualizacao.get()
            != "professor"
        ):
            return

        self._carregar_professor(
            professor,
        )

    def _carregar_lotacoes(
        self,
        turma: str,
    ) -> None:
        """
        Carrega as lotações da turma.
        """

        self._limpar_linhas()

        try:
            lotacoes = self._controller.listar_por_turma(
                turma,
            )

        except ValueError as erro:
            messagebox.showerror(
                "Lotações",
                str(erro),
            )
            return

        self._professores_originais = {lotacao.professor for lotacao in lotacoes}

        for lotacao in lotacoes:
            self._criar_linha(
                descricao=lotacao.professor,
                quantidade=lotacao.quantidade,
                permitir_remocao=True,
            )

        self._atualizar_total()

    def _limpar_linhas(
        self,
    ) -> None:
        """
        Remove todas as linhas da tela.
        """

        for widget in self.frame_linhas.winfo_children():
            widget.destroy()

        self._linhas.clear()

    def _criar_linha(
        self,
        descricao: str,
        quantidade: int,
        permitir_remocao: bool = True,
    ) -> None:
        """
        Cria uma linha editável de lotação.
        """

        if descricao in self._linhas:
            return

        linha = ctk.CTkFrame(
            self.frame_linhas,
            corner_radius=6,
        )

        linha.pack(
            fill="x",
            padx=4,
            pady=3,
        )

        linha.grid_columnconfigure(
            0,
            weight=1,
        )

        label_descricao = ctk.CTkLabel(
            linha,
            text=descricao,
            anchor="w",
            font=(
                "Segoe UI",
                13,
            ),
        )

        label_descricao.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=14,
            pady=8,
        )

        self.label_adicionar_professor.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=14,
            pady=8,
        )

        entry_quantidade = ctk.CTkEntry(
            linha,
            width=90,
            justify="center",
        )

        entry_quantidade.insert(
            0,
            str(quantidade),
        )

        entry_quantidade.grid(
            row=0,
            column=1,
            padx=8,
            pady=8,
        )

        entry_quantidade.bind(
            "<KeyRelease>",
            lambda _evento: self._atualizar_total(),
        )

        if permitir_remocao:

            botao_remover = ctk.CTkButton(
                linha,
                text="Remover",
                width=90,
                fg_color="#C62828",
                hover_color="#A61F1F",
                command=lambda nome=descricao: self._remover_professor(nome),
            )

            botao_remover.grid(
                row=0,
                column=2,
                padx=(8, 14),
                pady=8,
            )

        self._linhas[descricao] = {
            "frame": linha,
            "entry": entry_quantidade,
        }

    def _adicionar_professor(
        self,
    ) -> None:
        """
        Adiciona um professor à turma.
        """

        professor = self.combo_professor.get().strip()

        if not professor:
            messagebox.showwarning(
                "Lotações",
                "Selecione um professor.",
            )
            return

        if professor in self._linhas:
            messagebox.showwarning(
                "Lotações",
                "Esse professor já está lotado " "na turma selecionada.",
            )
            return

        self._criar_linha(
            descricao=...,
            quantidade=...,
        )

        self._atualizar_total()

    def _remover_professor(
        self,
        professor: str,
    ) -> None:
        """
        Remove uma linha da tela.
        """

        dados = self._linhas.pop(
            professor,
            None,
        )

        if dados is None:
            return

        frame = dados["frame"]

        if isinstance(
            frame,
            ctk.CTkFrame,
        ):
            frame.destroy()

        self._atualizar_total()

    def _ler_quantidades(
        self,
    ) -> dict[str, int]:
        """
        Lê e valida as quantidades informadas.
        """

        quantidades: dict[str, int] = {}

        for professor, dados in self._linhas.items():

            entry = dados["entry"]

            if not isinstance(
                entry,
                ctk.CTkEntry,
            ):
                continue

            texto = entry.get().strip()

            try:
                quantidade = int(texto)

            except ValueError as erro:
                raise ValueError(
                    f"Informe uma quantidade válida " f"para {professor}."
                ) from erro

            if quantidade <= 0:
                raise ValueError(
                    f"A quantidade de aulas de "
                    f"{professor} deve ser maior "
                    f"que zero."
                )

            if quantidade > self.CARGA_TURMA:
                raise ValueError(
                    f"A quantidade de aulas de "
                    f"{professor} não pode ser maior "
                    f"que {self.CARGA_TURMA}."
                )

            quantidades[professor] = quantidade

        return quantidades

    def _calcular_total_tela(
        self,
    ) -> int:
        """
        Calcula o total preenchido na tela.
        """

        total = 0

        for dados in self._linhas.values():

            entry = dados["entry"]

            if not isinstance(
                entry,
                ctk.CTkEntry,
            ):
                continue

            try:
                total += int(entry.get().strip())

            except ValueError:
                continue

        return total

    def _atualizar_total(
        self,
    ) -> None:
        """
        Atualiza o indicador de carga da turma.
        """

        total = self._calcular_total_tela()

        if total == self.CARGA_TURMA:

            texto = (
                f"🟢 {total} / "
                f"{self.CARGA_TURMA} aulas"
            )

            cor = "#16803A"

        elif total < self.CARGA_TURMA:

            texto = (
                f"🟡 {total} / "
                f"{self.CARGA_TURMA} aulas"
            )

            cor = "#D97706"

        else:

            texto = (
                f"🔴 {total} / "
                f"{self.CARGA_TURMA} aulas"
            )

            cor = "#C62828"

        self.label_total.configure(
            text=texto,
            text_color=cor,
        )

    def _recarregar_turma(
        self,
    ) -> None:
        """
        Descarta alterações não salvas.
        """

        turma = self.combo_turma.get().strip()

        if turma:
            self._carregar_lotacoes(turma)

    def _salvar(
        self,
    ) -> None:
        """
        Salva todas as lotações da turma.
        """

        turma = self.combo_turma.get().strip()

        if not turma:
            messagebox.showwarning(
                "Lotações",
                "Selecione uma turma.",
            )
            return

        try:
            quantidades = self._ler_quantidades()

            total = sum(quantidades.values())

            if total != self.CARGA_TURMA:
                raise ValueError(
                    f"A turma {turma} deve possuir "
                    f"exatamente {self.CARGA_TURMA} "
                    f"aulas. Total informado: {total}."
                )

            professores_atuais = set(quantidades)

            professores_removidos = self._professores_originais - professores_atuais

            for professor in professores_removidos:
                self._controller.excluir(
                    turma=turma,
                    professor=professor,
                )

            for professor, quantidade in quantidades.items():
                self._controller.salvar(
                    turma=turma,
                    professor=professor,
                    quantidade=quantidade,
                )

            self._carregar_lotacoes(turma)

            gerar = messagebox.askyesno(
                "Lotações salvas",
                (
                    "As lotações foram salvas com sucesso.\n\n"
                    "Deseja gerar um novo horário agora?"
                ),
            )

            if gerar:
                self._gerar_horario()

        except ValueError as erro:
            messagebox.showerror(
                "Lotações",
                str(erro),
            )

        except Exception as erro:
            messagebox.showerror(
                "Lotações",
                ("Não foi possível salvar as " f"lotações.\n\n{erro}"),
            )

    def _gerar_horario(self) -> None:
        """
        Gera um novo horário e abre
        automaticamente a visualização.
        """

        try:

            aplicativo = self.winfo_toplevel()

            if not hasattr(
                aplicativo,
                "gerar_novo_horario",
            ):
                raise RuntimeError(
                    "A janela principal não possui o método "
                    "de geração de horários."
                )

            if not hasattr(
                aplicativo,
                "abrir_visualizacao",
            ):
                raise RuntimeError(
                    "A janela principal não possui o método "
                    "de abertura da visualização."
                )

            aplicativo.gerar_novo_horario()

            messagebox.showinfo(
                "Horário gerado",
                (
                    "O novo horário foi gerado com sucesso.\n\n"
                    "A visualização será aberta agora."
                ),
            )

            aplicativo.abrir_visualizacao()

        except Exception as erro:

            messagebox.showerror(
                "Erro na geração",
                (
                    "Não foi possível gerar o novo horário."
                    f"\n\n{erro}"
                ),
            )

    def _alterar_modo(
        self,
    ) -> None:
        """
        Alterna entre os modos de visualização.
        """

        modo = self._modo_visualizacao.get()

        if modo == "turma":

            self.combo_turma.configure(
                state="readonly",
            )

            self.combo_professor.configure(
                state="readonly",
            )

            self.botao_adicionar.configure(
                state="normal",
            )

            self.label_turma.configure(
                text="Turma",
            )

            turma = self.combo_turma.get()

            if turma:
                self._carregar_lotacoes(
                    turma,
                )

            return

        self.combo_turma.configure(
            state="disabled",
        )

        self.combo_professor.configure(
            state="readonly",
        )

        self.botao_adicionar.configure(
            state="disabled",
        )

        self.label_turma.configure(
            text="Professor",
        )

        professor = self.combo_professor.get()

        if professor:
            self._carregar_professor(
                professor,
            )

    def _carregar_professor(
        self,
        professor: str,
    ) -> None:
        """
        Carrega a distribuição de aulas
        de um professor.
        """

        self._limpar_linhas()

        try:

            lotacoes = (
                self._controller.listar_por_professor(
                    professor,
                )
            )

        except ValueError as erro:

            messagebox.showerror(
                "Professor",
                str(erro),
            )

            return

        for lotacao in lotacoes:

            self._criar_linha(
                descricao=lotacao.turma,
                quantidade=lotacao.quantidade,
                permitir_remocao=False,
            )

        self._atualizar_total()
