"""
Gerador de horários da escola inteira.
"""

from ortools.sat.python import cp_model
from repository.restricao_repository import RestricaoRepository


class GeradorEscola:
    """
    Gera simultaneamente os horários de várias turmas.
    """

    DIAS = ("SEG", "TER", "QUA", "QUI", "SEX")
    AULAS = range(1, 8)

    def __init__(self, lotacoes: dict[str, dict[str, int]]) -> None:
        self.lotacoes = lotacoes
        self.modelo = cp_model.CpModel()
        self.solver = cp_model.CpSolver()
        self.variaveis = {}
        self.restricoes = RestricaoRepository.listar()

    def criar_variaveis(self) -> None:
        """
        Cria uma variável para turma, professor, dia e aula.
        """
        for turma, lotacao in self.lotacoes.items():
            for professor in lotacao:
                for dia in self.DIAS:
                    for aula in self.AULAS:
                        chave = (turma, professor, dia, aula)

                        self.variaveis[chave] = self.modelo.new_bool_var(
                            f"{turma}_{professor}_{dia}_{aula}"
                        )

    def adicionar_uma_aula_por_horario(self) -> None:
        """
        Garante exatamente um professor em cada horário de cada turma.
        """
        for turma, lotacao in self.lotacoes.items():
            for dia in self.DIAS:
                for aula in self.AULAS:
                    self.modelo.add_exactly_one(
                        self.variaveis[(turma, professor, dia, aula)]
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
                        self.variaveis[(turma, professor, dia, aula)]
                        for dia in self.DIAS
                        for aula in self.AULAS
                    )
                    == quantidade
                )

    

    def adicionar_disponibilidades(self) -> None:
        """
        Impede que um professor seja alocado fora de sua disponibilidade.
        """

        for professor, restricoes in self.restricoes.items():

            horarios_permitidos = None

        for restricao in restricoes:
            if restricao["tipo"] == "disponibilidade":
                horarios_permitidos = restricao["horarios"]
                break

        if horarios_permitidos is None:
            continue

        for turma, lotacao in self.lotacoes.items():

            if professor not in lotacao:
                continue

            for dia in self.DIAS:
                for aula in self.AULAS:

                    if (dia, aula) in horarios_permitidos:
                        continue

                    self.modelo.add(
                        self.variaveis[
                            (turma, professor, dia, aula)
                        ] == 0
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
                        self.variaveis[(turma, professor, dia, aula)]
                        for turma, lotacao in self.lotacoes.items()
                        if professor in lotacao
                    ]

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
                    f"A turma {turma} possui {total} aulas."
                )

        self.criar_variaveis()
        self.adicionar_uma_aula_por_horario()
        self.adicionar_cargas_horarias()
        self.adicionar_maximo_diario()
        self.adicionar_sem_choques()

    def adicionar_maximo_diario(self) -> None:
    """
    Limita o número máximo de aulas por dia conforme as
    restrições de cada professor.
    """

    professores = {
        professor
        for lotacao in self.lotacoes.values()
        for professor in lotacao
    }

    for professor in professores:

        maximo = 6

        for restricao in self.restricoes.get(professor, []):
            if restricao["tipo"] == "maximo_diario":
                maximo = restricao["maximo"]

        for dia in self.DIAS:
            variaveis = [
                self.variaveis[(turma, professor, dia, aula)]
                for turma, lotacao in self.lotacoes.items()
                if professor in lotacao
                for aula in self.AULAS
            ]

            self.modelo.add(sum(variaveis) <= maximo)

            self.adicionar_maximo_diario()
            self.adicionar_disponibilidades()
            self.adicionar_sem_choques()

    def resolver(self) -> dict[str, dict[str, dict[int, str]]]:
        """
        Resolve e retorna as grades das turmas.
        """
        self.montar_modelo()

        self.solver.parameters.max_time_in_seconds = 60
        self.solver.parameters.num_search_workers = 8

        status = self.solver.solve(self.modelo)

        if status not in (
            cp_model.OPTIMAL,
            cp_model.FEASIBLE,
        ):
            raise ValueError("Nenhuma solução foi encontrada.")

        grades = {}

        for turma, lotacao in self.lotacoes.items():
            grades[turma] = {}

            for dia in self.DIAS:
                grades[turma][dia] = {}

                for aula in self.AULAS:
                    for professor in lotacao:
                        variavel = self.variaveis[
                            (turma, professor, dia, aula)
                        ]

                        if self.solver.value(variavel):
                            grades[turma][dia][aula] = professor
                            break

        return grades