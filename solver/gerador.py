"""
Gerador inicial de horários com OR-Tools.
"""

from ortools.sat.python import cp_model
from ortools.sat.python import cp_model

from solver.modelo import ModeloHorario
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

        self.variaveis = {}
        self.penalidades = []


    def criar_variaveis(self) -> None:
        """
        Cria uma variável booleana para cada professor, dia e aula.
        """
        for professor in self.lotacao:
            for dia in self.DIAS:
                for aula in self.AULAS:
                    chave = (professor, dia, aula)

                    self.variaveis[chave] = self.modelo.new_bool_var(
                        f"{professor}_{dia}_{aula}"
                    )

    def adicionar_restricao_uma_aula_por_horario(self) -> None:
        """
        Garante exatamente um professor em cada horário da turma.
        """
        for dia in self.DIAS:
            for aula in self.AULAS:
                self.modelo.add_exactly_one(
                    self.variaveis[(professor, dia, aula)]
                    for professor in self.lotacao
                )

    def adicionar_restricao_carga_horaria(self) -> None:
        """
        Garante a carga semanal exata de cada professor.
        """
        for professor, quantidade in self.lotacao.items():
            self.modelo.add(
                sum(
                    self.variaveis[(professor, dia, aula)]
                    for dia in self.DIAS
                    for aula in self.AULAS
                )
                == quantidade
            )

    def adicionar_restricao_maximo_diario(
        self,
        maximo: int = 6
    ) -> None:
        """
        Limita a quantidade diária de aulas de cada professor.
        """
        for professor in self.lotacao:
            for dia in self.DIAS:
                self.modelo.add(
                    sum(
                        self.variaveis[(professor, dia, aula)]
                        for aula in self.AULAS
                    )
                    <= maximo
                )

    def montar_modelo(self) -> None:
        """
        Cria o modelo inicial completo.
        """
        if sum(self.lotacao.values()) != 35:
            raise ValueError(
                "A lotação da turma deve totalizar exatamente 35 aulas."
            )

        self.criar_variaveis()
        self.adicionar_restricao_uma_aula_por_horario()
        self.adicionar_restricao_carga_horaria()
        self.adicionar_restricao_maximo_diario()
        self.adicionar_restricao_pp_professor_base(
            professor="Wagner",
            minimo=15,
            maximo=15
        )

        self.adicionar_restricao_disponibilidade(
            professor="Ademildo",
            horarios_permitidos={
                ("SEG", 5), ("SEG", 6), ("SEG", 7),
                ("TER", 5), ("TER", 6), ("TER", 7),
                ("QUA", 5), ("QUA", 6), ("QUA", 7),
            }
        )

        self.adicionar_restricao_disponibilidade(
            professor="Luana",
            horarios_permitidos={
                (dia, aula)
                for dia in self.DIAS
                for aula in range(5, 8)
            }
        )
        self.adicionar_funcao_objetivo()

    def resolver(self) -> dict[str, dict[int, str]]:
        """
        Resolve o modelo e retorna a grade semanal.
        """
        self.montar_modelo()

        self.solver.parameters.max_time_in_seconds = 60
        self.solver.parameters.num_search_workers = 8
        self.solver.parameters.log_search_progress = True

        status = self.solucionador.resolver(
            self.modelo_horario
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
                    variavel = self.variaveis[(professor, dia, aula)]

                    if self.solver.value(variavel):
                        grade[dia][aula] = professor
                        break

        return grade

    def adicionar_restricao_disponibilidade(
            self,
            professor: str,
            horarios_permitidos: set[tuple[str, int]]
    ) -> None:
        """
        Permite o professor somente nos horários informados.
        """
        for dia in self.DIAS:
            for aula in self.AULAS:
                if (dia, aula) not in horarios_permitidos:
                    self.modelo.add(
                        self.variaveis[(professor, dia, aula)] == 0
                    )

    def adicionar_restricao_pp_professor_base(
            self,
            professor: str,
            minimo: int = 14,
            maximo: int = 16
    ) -> None:
        """
        Define a quantidade de aulas do professor base no PP.
        """
        aulas_pp = sum(
            self.variaveis[(professor, dia, aula)]
            for dia in self.DIAS
            for aula in range(1, 5)
        )

        self.modelo.add(aulas_pp >= minimo)
        self.modelo.add(aulas_pp <= maximo)

    def adicionar_funcao_objetivo(self) -> None:
        """
        Define a função objetivo do modelo.
        """
        if self.penalidades:
            self.modelo.minimize(sum(self.penalidades))

    def adicionar_funcao_objetivo(self) -> None:
        """
        Define a função objetivo do modelo.
        """
        if self.penalidades:
            self.modelo.minimize(
                sum(self.penalidades)
            )