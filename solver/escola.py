"""
Gerador de horários da escola inteira.
"""

from ortools.sat.python import cp_model


class GeradorEscola:
    """
    Gera simultaneamente os horários de várias turmas.
    """

    DIAS = ("SEG", "TER", "QUA", "QUI", "SEX")
    AULAS = range(1, 8)

    def __init__(
        self,
        lotacoes: dict[str, dict[str, int]],
    ) -> None:
        self.lotacoes = lotacoes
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

    def adicionar_maximo_diario(
        self,
        maximo: int = 6,
    ) -> None:
        """
        Limita a quantidade diária de aulas de cada professor.
        """
        professores = {
            professor
            for lotacao in self.lotacoes.values()
            for professor in lotacao
        }

        for professor in professores:
            for dia in self.DIAS:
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
                    for aula in self.AULAS
                ]

                if variaveis_professor:
                    self.modelo.add(
                        sum(variaveis_professor) <= maximo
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
        for turma, lotacao in self.lotacoes.items():
            total = sum(lotacao.values())

            if total != 35:
                raise ValueError(
                    f"A turma {turma} possui {total} aulas. "
                    "Cada turma deve possuir exatamente 35 aulas."
                )

        self.criar_variaveis()
        self.adicionar_uma_aula_por_horario()
        self.adicionar_cargas_horarias()
        self.adicionar_maximo_diario()
        self.adicionar_sem_choques()

    def resolver(
        self,
    ) -> dict[str, dict[str, dict[int, str]]]:
        """
        Resolve o modelo e retorna as grades das turmas.
        """
        self.montar_modelo()

        self.solver.parameters.max_time_in_seconds = 60
        self.solver.parameters.num_search_workers = 8
        self.solver.parameters.log_search_progress = False

        status = self.solver.solve(self.modelo)

        if status not in (
            cp_model.OPTIMAL,
            cp_model.FEASIBLE,
        ):
            raise ValueError(
                "Nenhuma grade válida foi encontrada para a escola."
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