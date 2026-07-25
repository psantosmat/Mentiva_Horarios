"""
Gerador de horários com OR-Tools.
"""

from ortools.sat.python import cp_model

from solver.modelo import ModeloHorario
from solver.objetivo import FuncaoObjetivo
from solver.penalidades import AplicadorPenalidades
from solver.restricoes import AplicadorRestricoes
from solver.solucionador import SolucionadorHorario


class GeradorHorario:
    """
    Gera a distribuição semanal de professores em uma turma.
    """

    DIAS = ["SEG", "TER", "QUA", "QUI", "SEX"]
    AULAS = range(1, 8)

    def __init__(self, lotacao: dict[str, int]) -> None:
        """
        Inicializa o gerador.
        """
        self.lotacao = lotacao

        self.modelo_horario = ModeloHorario()
        self.solucionador = SolucionadorHorario()

        self.modelo = self.modelo_horario.modelo
        self.solver = self.solucionador.solver

        self.variaveis: dict[
            tuple[str, str, int],
            cp_model.IntVar,
        ] = {}

        self.penalidades: list[cp_model.LinearExpr] = []

    def criar_variaveis(self) -> None:
        """
        Cria uma variável booleana para cada professor,
        dia e aula.
        """
        for professor in self.lotacao:
            for dia in self.DIAS:
                for aula in self.AULAS:
                    chave = (
                        professor,
                        dia,
                        aula,
                    )

                    self.variaveis[chave] = self.modelo.new_bool_var(
                        f"{professor}_{dia}_{aula}"
                    )

    def obter_variavel(
        self,
        professor: str,
        dia: str,
        aula: int,
    ) -> cp_model.IntVar:
        """
        Retorna a variável associada ao professor,
        dia e aula.
        """
        chave = (
            professor,
            dia,
            aula,
        )

        if chave not in self.variaveis:
            raise KeyError(
                "Variável não encontrada para " f"{professor}, {dia}, aula {aula}."
            )

        return self.variaveis[chave]

    def validar_lotacao(self) -> None:
        """
        Valida a carga horária total da turma.
        """
        total_cargas = sum(self.lotacao.values())
        total_horarios = len(self.DIAS) * len(self.AULAS)

        print(f"Total das cargas: {total_cargas}")
        print("Total de horários da turma: " f"{total_horarios}")

        if total_cargas != total_horarios:
            raise ValueError(
                f"A turma possui {total_horarios} horários, "
                f"mas as cargas somam {total_cargas}."
            )

        for professor, carga in self.lotacao.items():
            if carga <= 0:
                raise ValueError(f"A carga de {professor} deve ser " "maior que zero.")

    def montar_modelo(self) -> None:
        """
        Cria o modelo completo.
        """
        self.validar_lotacao()
        self.criar_variaveis()

        aplicador_restricoes = AplicadorRestricoes(self)
        aplicador_restricoes.aplicar()

        objetivo = FuncaoObjetivo(self)

        aplicador_penalidades = AplicadorPenalidades(
            self,
            objetivo,
        )
        aplicador_penalidades.aplicar()

        objetivo.aplicar()

    def resolver(
        self,
    ) -> dict[str, dict[int, str]]:
        """
        Resolve o modelo e retorna a grade semanal.
        """
        self.montar_modelo()

        self.solver.parameters.max_time_in_seconds = 60
        self.solver.parameters.num_search_workers = 8
        self.solver.parameters.log_search_progress = False

        status = self.solucionador.resolver(self.modelo_horario)

        print("\nRESULTADO DO SOLVER")
        print(
            "Status:",
            self.solver.status_name(status),
        )

        if status not in (
            cp_model.OPTIMAL,
            cp_model.FEASIBLE,
        ):
            raise ValueError("Nenhuma grade válida foi encontrada.")

        grade: dict[str, dict[int, str]] = {}

        for dia in self.DIAS:
            grade[dia] = {}

            for aula in self.AULAS:
                for professor in self.lotacao:
                    variavel = self.obter_variavel(
                        professor,
                        dia,
                        aula,
                    )

                    if self.solver.value(variavel):
                        grade[dia][aula] = professor
                        break

        return grade
