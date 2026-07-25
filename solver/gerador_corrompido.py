"""
Gerador inicial de horários com OR-Tools.
"""

from solver.restricoes import AplicadorRestricoes
from solver.objetivo import FuncaoObjetivo
from solver.penalidades import AplicadorPenalidades

from collections.abc import Callable
from typing import Any

from ortools.sat.python import cp_model

from repository.restricao_repository import RestricaoRepository
from solver.modelo import ModeloHorario
from solver.solucionador import SolucionadorHorario


RegraRestricao = dict[str, Any]
HandlerRestricao = Callable[[str, RegraRestricao], None]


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
            Cria uma variável booleana para cada professor, dia e aula.
            """
            for professor in self.lotacao:
                for dia in self.DIAS:
                    for aula in self.AULAS:
                        chave = (professor, dia, aula)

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
        Retorna a variável do modelo associada ao professor,
        dia e aula.
        """
        return self.variaveis[(professor, dia, aula)]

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

    def obter_variavel(
        self,
        professor: str,
        dia: str,
        aula: int,
    ) -> cp_model.IntVar:
        """
        Retorna a variável do modelo associada ao professor,
        dia e aula.
        """
        return self.variaveis[(professor, dia, aula)]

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
        maximo: int = 6,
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

    def adicionar_restricao_disponibilidade(
        self,
        professor: str,
        horarios_permitidos: set[tuple[str, int]],
    ) -> None:
        """
        Permite o professor somente nos horários informados.
        """
        if professor not in self.lotacao:
            return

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
        maximo: int = 16,
    ) -> None:
        """
        Define a quantidade de aulas do professor base no PP.
        """
        if professor not in self.lotacao:
            return

        if minimo < 0:
            raise ValueError(
                "O mínimo de aulas no PP não pode ser negativo."
            )

        if maximo < minimo:
            raise ValueError(
                "O máximo de aulas no PP não pode ser menor que o mínimo."
            )

        carga_professor = self.lotacao[professor]

        if minimo > carga_professor:
            raise ValueError(
                f"O mínimo de aulas no PP de {professor} é maior "
                "que sua carga horária."
            )

        aulas_pp = sum(
            self.variaveis[(professor, dia, aula)]
            for dia in self.DIAS
            for aula in range(1, 5)
        )

        self.modelo.add(aulas_pp >= minimo)
        self.modelo.add(aulas_pp <= min(maximo, carga_professor))

    def obter_handlers_restricoes(
        self,
    ) -> dict[str, HandlerRestricao]:
        """
        Retorna os handlers responsáveis por aplicar cada restrição.
        """
        return {
            "pp_base": self._aplicar_restricao_pp_base,
            "disponibilidade": (
                self._aplicar_restricao_disponibilidade
            ),
        }

    def _aplicar_restricao_disponibilidade(
        self,
        professor: str,
        regra: RegraRestricao,
    ) -> None:
        """
        Aplica uma restrição de disponibilidade.
        """
        horarios = regra.get("horarios")

        if horarios is None:
            raise ValueError(
                f"A disponibilidade de {professor} não possui horários."
            )

        horarios_permitidos = {
            (dia, aula)
            for dia, aula in horarios
        }

        self.adicionar_restricao_disponibilidade(
            professor,
            horarios_permitidos,
        )

    def _aplicar_restricao_disponibilidade(
        self,
        professor: str,
        regra: RegraRestricao,
    ) -> None:
        """
        Aplica uma restrição de disponibilidade.
        """
        horarios = regra.get("horarios")

        if horarios is None:
            raise ValueError(
                f"A disponibilidade de {professor} não possui horários."
            )

        horarios_permitidos = {
            (dia, aula)
            for dia, aula in horarios
        }

        

    def carregar_restricoes(self) -> None:
        """
        Carrega e aplica as restrições cadastradas.
        """
        restricoes = RestricaoRepository.listar()
        handlers = self.obter_handlers_restricoes()

        for professor, regras in restricoes.items():
            if professor not in self.lotacao:
                continue

            for regra in regras:
                tipo = regra.get("tipo")

                if not tipo:
                    raise ValueError(
                        f"Existe uma restrição sem tipo para {professor}."
                    )

                handler = handlers.get(tipo)

                if handler is None:
                    raise ValueError(
                        f"Tipo de restrição desconhecido: {tipo}."
                    )

                handler(professor, regra)

    def adicionar_funcao_objetivo(self) -> None:
        """
        Define a função objetivo do modelo.
        """
        if self.penalidades:
            self.modelo.minimize(sum(self.penalidades))

    def montar_modelo(self) -> None:
        """
        Cria o modelo completo.
        """
        if sum(self.lotacao.values()) != 35:
            raise ValueError(
                "A lotação da turma deve totalizar exatamente 35 aulas."
            )

        self.criar_variaveis()

        restricoes = AplicadorRestricoes(self)
        restricoes.aplicar()

        objetivo = FuncaoObjetivo(self)

        penalidades = AplicadorPenalidades(
            self,
            objetivo,
        )
        penalidades.aplicar()

        objetivo.aplicar()


    def resolver(self) -> dict[str, dict[int, str]]:
        """
        Resolve o modelo e retorna a grade semanal.
        """
        self.montar_modelo()

        self.solver.parameters.max_time_in_seconds = 60
        self.solver.parameters.num_search_workers = 8
        self.solver.parameters.log_search_progress = False

        status = self.solucionador.resolver(
            self.modelo_horario
        )

        if status not in (
            cp_model.OPTIMAL,
            cp_model.FEASIBLE,
        ):
            raise ValueError(
                "Nenhuma grade válida foi encontrada."
            )

        grade: dict[str, dict[int, str]] = {}

        for dia in self.DIAS:
            grade[dia] = {}

            for aula in self.AULAS:
                for professor in self.lotacao:
                    variavel = self.variaveis[
                        (professor, dia, aula)
                    ]

                    if self.solver.value(variavel):
                        grade[dia][aula] = professor
                        break

        return grade