"""
Gerador de horários da escola inteira.
"""

from ortools.sat.python import cp_model

from solver.objetivo import FuncaoObjetivo
from solver.penalidades_escola import AplicadorPenalidadesEscola
from solver.restricoes_escola import AplicadorRestricoesEscola
from repository.restricao_repository import RestricaoRepository

class GeradorEscola:
    """
    Gera simultaneamente os horários de várias turmas.
    """

    DIAS = ("SEG", "TER", "QUA", "QUI", "SEX")
    AULAS = range(1, 8)

    def __init__(
        self,
        lotacoes: dict[str, dict[str, int]],
        professores_restritos: set[str] | None = None,
    ) -> None:
        self.lotacoes = lotacoes
        self.professores_restritos = professores_restritos

        self.modelo = cp_model.CpModel()
        self.solver = cp_model.CpSolver()

        self.variaveis: dict[
            tuple[str, str, str, int],
            cp_model.IntVar,
        ] = {}

    def criar_variaveis(self) -> None:
        """
        Cria uma variável para turma, professor, dia e aula.
        """
        for turma, lotacao in self.lotacoes.items():
            for professor in lotacao:
                for dia in self.DIAS:
                    for aula in self.AULAS:
                        chave = (
                            turma,
                            professor,
                            dia,
                            aula,
                        )

                        self.variaveis[chave] = (
                            self.modelo.new_bool_var(
                                f"{turma}_{professor}_{dia}_{aula}"
                            )
                        )

    def adicionar_uma_aula_por_horario(self) -> None:
        """
        Garante exatamente um professor em cada horário de cada turma.
        """
        for turma, lotacao in self.lotacoes.items():
            for dia in self.DIAS:
                for aula in self.AULAS:
                    self.modelo.add_exactly_one(
                        self.variaveis[
                            (
                                turma,
                                professor,
                                dia,
                                aula,
                            )
                        ]
                        for professor in lotacao
                    )

    def adicionar_cargas_horarias(self) -> None:
        """
        Garante a carga exata de cada professor em cada turma.
        """
        for turma, lotacao in self.lotacoes.items():
            for professor, quantidade in lotacao.items():
                self.modelo.add(
                    sum(
                        self.variaveis[
                            (
                                turma,
                                professor,
                                dia,
                                aula,
                            )
                        ]
                        for dia in self.DIAS
                        for aula in self.AULAS
                    )
                    == quantidade
                )

    def adicionar_maximo_diario_por_turma(
        self,
        maximo: int = 6,
    ) -> None:
        """
        Limita a quantidade diária de aulas de cada professor
        dentro de uma mesma turma.

        O professor pode ultrapassar esse total no conjunto da
        escola, desde que as aulas estejam distribuídas em turmas
        diferentes e não exista choque de horário.
        """
        if maximo <= 0:
            raise ValueError(
                "O máximo diário por turma deve ser maior que zero."
            )

        for turma, lotacao in self.lotacoes.items():
            for professor in lotacao:
                for dia in self.DIAS:
                    variaveis = [
                        self.variaveis[
                            (
                                turma,
                                professor,
                                dia,
                                aula,
                            )
                        ]
                        for aula in self.AULAS
                    ]

                    self.modelo.add(
                        sum(variaveis) <= maximo
                    )

    def adicionar_sem_choques(self) -> None:
        """
        Impede um professor de estar em duas turmas no mesmo horário.
        """
        professores = {
            professor
            for lotacao in self.lotacoes.values()
            for professor in lotacao
        }

        for professor in professores:
            for dia in self.DIAS:
                for aula in self.AULAS:
                    variaveis_professor = [
                        self.variaveis[
                            (
                                turma,
                                professor,
                                dia,
                                aula,
                            )
                        ]
                        for turma, lotacao in self.lotacoes.items()
                        if professor in lotacao
                    ]

                    if variaveis_professor:
                        self.modelo.add(
                            sum(variaveis_professor) <= 1
                        )

    def montar_modelo(self) -> None:
        """
        Monta o modelo completo da escola.
        """
        self.criar_variaveis()

        AplicadorRestricoesEscola(self).aplicar()

        objetivo = FuncaoObjetivo(self)

        aplicador_penalidades = AplicadorPenalidadesEscola(
            gerador=self,
            objetivo=objetivo,
        )
        aplicador_penalidades.aplicar()

        objetivo.aplicar()

    def proibir_solucao(
        self,
        grades: dict[str, dict[str, dict[int, str]]],
    ) -> None:
        """
        Impede que o solver reproduza exatamente
        uma solução já encontrada.
        """

        variaveis_da_solucao = []

        for turma, grade_turma in grades.items():
            for dia, grade_dia in grade_turma.items():
                for aula, professor in grade_dia.items():
                    chave = (
                        turma,
                        professor,
                        dia,
                        aula,
                    )

                    if chave not in self.variaveis:
                        raise KeyError(
                            "Variável não encontrada para "
                            f"{turma}, {professor}, {dia}, "
                            f"aula {aula}."
                        )

                    variaveis_da_solucao.append(
                        self.variaveis[chave]
                    )

        if not variaveis_da_solucao:
            raise ValueError(
                "A solução informada não possui aulas."
            )

        self.modelo.add(
            sum(variaveis_da_solucao)
            <= len(variaveis_da_solucao) - 1
        )
    
    def resolver(
        self,
        solucoes_proibidas: list[
            dict[str, dict[str, dict[int, str]]]
        ] | None = None,
    ) -> dict[str, dict[str, dict[int, str]]]:
        """
        Resolve o modelo e retorna as grades das turmas.

        Permite impedir a repetição exata de soluções
        encontradas anteriormente.
        """
        self.montar_modelo()

        for grades in solucoes_proibidas or []:
            self.proibir_solucao(grades)

        self.solver.parameters.max_time_in_seconds = 180
        self.solver.parameters.num_search_workers = 8
        self.solver.parameters.log_search_progress = False

        status = self.solver.solve(self.modelo)

        nome_status = self.solver.status_name(status)

        print()
        print("=" * 60)
        print("RESULTADO DO SOLVER")
        print("=" * 60)
        print(f"Status: {nome_status}")
        print(f"Tempo: {self.solver.wall_time:.2f} segundos")
        print(f"Conflitos: {self.solver.num_conflicts}")
        print(f"Ramificações: {self.solver.num_branches}")
        print("=" * 60)

        if status == cp_model.INFEASIBLE:
            raise ValueError(
                "O modelo foi considerado INVIÁVEL pelo solver."
            )

        if status == cp_model.MODEL_INVALID:
            raise ValueError(
                "O modelo matemático foi considerado inválido."
            )

        if status == cp_model.UNKNOWN:
            raise ValueError(
                "O solver atingiu o limite de tempo sem encontrar "
                "uma solução e sem provar que o modelo é inviável."
            )

        if status not in (
            cp_model.OPTIMAL,
            cp_model.FEASIBLE,
        ):
            raise ValueError(
                f"O solver terminou com o status {nome_status}."
            )

        grades: dict[
            str,
            dict[str, dict[int, str]],
        ] = {}

        for turma, lotacao in self.lotacoes.items():
            grades[turma] = {}

            for dia in self.DIAS:
                grades[turma][dia] = {}

                for aula in self.AULAS:
                    for professor in lotacao:
                        variavel = self.variaveis[
                            (
                                turma,
                                professor,
                                dia,
                                aula,
                            )
                        ]

                        if self.solver.value(variavel):
                            grades[turma][dia][aula] = professor
                            break

        return grades
    

    @classmethod
    def diagnosticar_restricoes(
        cls,
        lotacoes: dict[str, dict[str, int]],
    ) -> None:
        """
        Adiciona progressivamente as restrições dos professores,
        reconstruindo o modelo a cada teste.
        """
        restricoes = RestricaoRepository.listar()
        professores_ativos: set[str] = set()

        print()
        print("=" * 64)
        print("DIAGNÓSTICO PROGRESSIVO DAS RESTRIÇÕES")
        print("=" * 64)

        for professor in restricoes:
            professores_ativos.add(professor)

            gerador = cls(
                lotacoes=lotacoes,
                professores_restritos=set(professores_ativos),
            )

            gerador.montar_modelo()

            gerador.solver.parameters.max_time_in_seconds = 30
            gerador.solver.parameters.num_search_workers = 8
            gerador.solver.parameters.log_search_progress = False

            status = gerador.solver.solve(
                gerador.modelo
            )

            nome_status = gerador.solver.status_name(
                status
            )

            if status in (
                cp_model.OPTIMAL,
                cp_model.FEASIBLE,
            ):
                simbolo = "✓"
            else:
                simbolo = "✗"

            print(
                f"{simbolo} Após adicionar {professor:<15} "
                f"Status: {nome_status}"
            )

            if status == cp_model.INFEASIBLE:
                print()
                print(
                    "A inviabilidade surgiu ao acrescentar "
                    f"as restrições de {professor}."
                )
                print(
                    "Isso pode representar conflito com uma "
                    "das restrições aplicadas anteriormente."
                )
                break

        print("=" * 64)
