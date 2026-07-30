"""
Página de visualização das grades.
"""

from collections.abc import Callable

import customtkinter as ctk

from interface.componentes.grade_horario import DIAS
from interface.componentes.grade_horario import GradeHorario
from modelos import AulaSelecionada
from interface.janelas.confirmar_troca import ConfirmarTrocaDialog
from services import TrocaAulasService


class VisualizacaoPage(ctk.CTkFrame):
    """
    Permite visualizar os horários por turma
    ou por professor.
    """

    def __init__(
        self,
        master,
        grades: dict | None = None,
        on_gerar_novo: Callable[[], dict] | None = None,
    ):

        super().__init__(master)

        self._grades = grades or {}
        self._on_gerar_novo = on_gerar_novo

        self._professores = self._listar_professores()

        self._primeira_aula = None

        self.grid_columnconfigure(
            0,
            weight=1,
        )

        titulo = ctk.CTkLabel(
            self,
            text="Visualização das Grades",
            font=("Segoe UI", 24, "bold"),
        )

        titulo.pack(
            pady=(25, 12),
        )

        self.botao_gerar = ctk.CTkButton(
            self,
            text="Gerar Novo Horário",
            width=210,
            height=38,
            command=self._gerar_novo_horario,
        )

        self.botao_gerar.pack(
            pady=(0, 8),
        )

        self.label_status = ctk.CTkLabel(
            self,
            text="",
            font=("Segoe UI", 12),
        )

        self.label_status.pack(
            pady=(0, 5),
        )

        self.area_selecao = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        self.area_selecao.pack(
            pady=(0, 10),
        )

        label_modo = ctk.CTkLabel(
            self.area_selecao,
            text="Visualizar por:",
            font=("Segoe UI", 13),
        )

        label_modo.grid(
            row=0,
            column=0,
            padx=(0, 8),
            pady=5,
        )

        self.combo_modo = ctk.CTkComboBox(
            self.area_selecao,
            values=[
                "Turma",
                "Professor",
            ],
            width=150,
            state="readonly",
            command=self._trocar_modo,
        )

        self.combo_modo.grid(
            row=0,
            column=1,
            padx=(0, 20),
            pady=5,
        )

        self.label_selecao = ctk.CTkLabel(
            self.area_selecao,
            text="Turma:",
            font=("Segoe UI", 13),
        )

        self.label_selecao.grid(
            row=0,
            column=2,
            padx=(0, 8),
            pady=5,
        )

        self.combo_selecao = ctk.CTkComboBox(
            self.area_selecao,
            width=220,
            state="readonly",
            command=self._trocar_selecao,
        )

        self.combo_selecao.grid(
            row=0,
            column=3,
            pady=5,
        )

        self.grade = GradeHorario(
            self,
            on_click=self._clicar_celula,
        )

        self.grade.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20,
        )

        self.combo_modo.set(
            "Turma",
        )

        self._carregar_turmas()

    from modelos import AulaSelecionada

    def _clicar_celula(
        self,
        dia: str,
        aula: int,
        professor_atual: str,
    ) -> None:
        """
        Controla a seleção das aulas para
        futura troca.
        """

        if self.combo_modo.get() != "Turma":

            self.label_status.configure(
                text=(
                    "A troca somente está disponível "
                    "na visualização por turma."
                ),
            )

            return

        turma = self.combo_selecao.get()

        if turma not in self._grades:
            return

        if self._primeira_aula is None:

            self._primeira_aula = AulaSelecionada(
                turma=turma,
                dia=dia,
                aula=aula,
                professor=professor_atual,
            )

            self.grade.selecionar_celula(
                dia,
                aula,
            )

            self.label_status.configure(
                text=(
                    "Primeira aula selecionada. "
                    "Clique na segunda aula."
                ),
            )

            return

        segunda_aula = AulaSelecionada(
            turma=turma,
            dia=dia,
            aula=aula,
            professor=professor_atual,
        )

        ConfirmarTrocaDialog(
            master=self,
            aula_origem=self._primeira_aula,
            aula_destino=segunda_aula,
            on_confirmar=lambda: self._executar_troca(
                self._primeira_aula,
                segunda_aula,
            ),
            on_cancelar=self._cancelar_troca,
        )

    def _salvar_aula(
        self,
        turma: str,
        dia: str,
        aula: int,
        novo_professor: str,
    ) -> None:
        """
        Atualiza uma aula da grade.
        """

        self._grades[turma][dia][aula] = novo_professor

        self._professores = self._listar_professores()

        self._exibir_turma(
            turma,
        )

        self.label_status.configure(
            text=(
                f"{turma} - {dia} - "
                f"{aula}ª aula atualizada para "
                f"{novo_professor}."
            ),
        )

        print(
            "Aula alterada:",
            turma,
            dia,
            aula,
            novo_professor,
        )

    def _gerar_novo_horario(
        self,
    ) -> None:
        """
        Gera um novo horário e atualiza
        imediatamente a visualização.
        """

        if self._on_gerar_novo is None:
            self.label_status.configure(
                text="A geração de horários não está disponível.",
            )
            return

        self.botao_gerar.configure(
            state="disabled",
            text="Gerando...",
        )

        self.label_status.configure(
            text="Gerando um novo horário...",
        )

        self.update_idletasks()

        try:
            novas_grades = self._on_gerar_novo()

            if not novas_grades:
                self.label_status.configure(
                    text="Nenhuma grade foi gerada.",
                )
                return

            self._grades = novas_grades
            self._professores = self._listar_professores()

            modo = self.combo_modo.get()

            if modo == "Professor":
                self._carregar_professores()
            else:
                self._carregar_turmas()

            self.label_status.configure(
                text=(
                    "Novo horário gerado com sucesso: " f"{len(self._grades)} turma(s)."
                ),
            )

        except Exception as erro:
            self.label_status.configure(
                text=("Não foi possível gerar o horário: " f"{erro}"),
            )

        finally:
            self.botao_gerar.configure(
                state="normal",
                text="Gerar Novo Horário",
            )

    def _listar_professores(
        self,
    ) -> list[str]:
        """
        Retorna os nomes dos professores encontrados
        em todas as grades.
        """

        professores = set()

        for grade_turma in self._grades.values():

            for aulas_dia in grade_turma.values():

                for professor in aulas_dia.values():

                    if professor:
                        professores.add(
                            str(professor),
                        )

        return sorted(
            professores,
            key=str.casefold,
        )

    def _trocar_modo(
        self,
        modo: str,
    ) -> None:
        """
        Alterna entre a visualização por turma
        e por professor.
        """

        self.label_status.configure(
            text="",
        )

        if modo == "Professor":
            self._carregar_professores()
        else:
            self._carregar_turmas()

    def _carregar_turmas(
        self,
    ) -> None:
        """
        Preenche o seletor com as turmas.
        """

        turmas = sorted(
            self._grades.keys(),
        )

        self.label_selecao.configure(
            text="Turma:",
        )

        if not turmas:
            self.combo_selecao.configure(
                values=["Nenhuma turma"],
            )

            self.combo_selecao.set(
                "Nenhuma turma",
            )

            self.grade.exibir({})

            return

        self.combo_selecao.configure(
            values=turmas,
        )

        primeira_turma = turmas[0]

        self.combo_selecao.set(
            primeira_turma,
        )

        self._exibir_turma(
            primeira_turma,
        )

    def _carregar_professores(
        self,
    ) -> None:
        """
        Preenche o seletor com os professores.
        """

        self.label_selecao.configure(
            text="Professor:",
        )

        if not self._professores:
            self.combo_selecao.configure(
                values=["Nenhum professor"],
            )

            self.combo_selecao.set(
                "Nenhum professor",
            )

            self.grade.exibir({})

            return

        self.combo_selecao.configure(
            values=self._professores,
        )

        primeiro_professor = self._professores[0]

        self.combo_selecao.set(
            primeiro_professor,
        )

        self._exibir_professor(
            primeiro_professor,
        )

    def _trocar_selecao(
        self,
        valor: str,
    ) -> None:
        """
        Atualiza a grade conforme o item selecionado.
        """

        self.label_status.configure(
            text="",
        )

        modo = self.combo_modo.get()

        if modo == "Professor":
            self._exibir_professor(
                valor,
            )
        else:
            self._exibir_turma(
                valor,
            )

    def _exibir_turma(
        self,
        turma: str,
    ) -> None:
        """
        Exibe a grade da turma selecionada.
        """

        if turma not in self._grades:
            self.grade.exibir({})
            return

        self.grade.exibir(
            self._grades[turma],
        )

    def _exibir_professor(
        self,
        professor: str,
    ) -> None:
        """
        Monta e exibe a grade semanal do professor.

        Em cada célula é apresentado o nome da turma.
        """

        grade_professor = {dia: {} for dia in DIAS}

        for turma, grade_turma in self._grades.items():

            for dia in DIAS:

                aulas_dia = grade_turma.get(
                    dia,
                    {},
                )

                for aula, nome_professor in aulas_dia.items():

                    if nome_professor != professor:
                        continue

                    grade_professor[dia][aula] = turma

        self.grade.exibir(
            grade_professor,
        )

    def _executar_troca(
        self,
        origem,
        destino,
    ) -> None:
        """
        Executa a troca das aulas.
        """

        erros = TrocaAulasService().trocar(
            self._grades,
            origem,
            destino,
        )

        self.grade.limpar_selecao()
        self._primeira_aula = None

        if erros:

            self.label_status.configure(
                text=erros[0],
            )

            return

        self._professores = self._listar_professores()

        self._exibir_turma(
            self.combo_selecao.get(),
        )

        self.label_status.configure(
            text="Troca realizada com sucesso.",
        )

    def _cancelar_troca(
            self,
        ) -> None:
            """
            Cancela a seleção das aulas.
            """

            self.grade.limpar_selecao()
            self._primeira_aula = None

            self.label_status.configure(
                text="Troca cancelada."
            )
