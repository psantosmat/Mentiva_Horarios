"""
Aplicação das restrições obrigatórias do solver.

As regras deste módulo são hard constraints:
não podem ser violadas pela solução.
"""

from typing import Any

from repository.restricao_repository import RestricaoRepository


RegraRestricao = dict[str, Any]


class AplicadorRestricoes:
    """
    Aplica todas as restrições obrigatórias ao modelo.
    """

    def __init__(self, gerador) -> None:
        self.gerador = gerador
        self.modelo = gerador.modelo

    def aplicar(self) -> None:
        """
        Aplica todas as hard constraints do modelo.
        """
        self.aplicar_uma_aula_por_horario()
        self.aplicar_carga_horaria()
        self.aplicar_maximo_diario()
        self.aplicar_restricoes_cadastradas()

    def aplicar_uma_aula_por_horario(self) -> None:
        """
        Garante exatamente um professor em cada horário da turma.
        """
        for dia in self.gerador.DIAS:
            for aula in self.gerador.AULAS:
                variaveis = [
                    self.gerador.obter_variavel(
                        professor,
                        dia,
                        aula,
                    )
                    for professor in self.gerador.lotacao
                ]

                self.modelo.add_exactly_one(
                    variaveis
                )

    def aplicar_carga_horaria(self) -> None:
        """
        Garante a carga horária semanal exata de cada professor.
        """
        for professor, carga in self.gerador.lotacao.items():
            variaveis = [
                self.gerador.obter_variavel(
                    professor,
                    dia,
                    aula,
                )
                for dia in self.gerador.DIAS
                for aula in self.gerador.AULAS
            ]

            self.modelo.add(
                sum(variaveis) == carga
            )

    def aplicar_maximo_diario(
        self,
        maximo: int = 6,
    ) -> None:
        """
        Limita a quantidade diária de aulas de cada professor.
        """
        if maximo <= 0:
            raise ValueError(
                "O máximo diário deve ser maior que zero."
            )

        for professor in self.gerador.lotacao:
            for dia in self.gerador.DIAS:
                variaveis = [
                    self.gerador.obter_variavel(
                        professor,
                        dia,
                        aula,
                    )
                    for aula in self.gerador.AULAS
                ]

                self.modelo.add(
                    sum(variaveis) <= maximo
                )

    def aplicar_restricoes_cadastradas(self) -> None:
        """
        Carrega e aplica as restrições cadastradas no repository.
        """
        restricoes = RestricaoRepository.listar()

        for professor, regras in restricoes.items():
            if professor not in self.gerador.lotacao:
                continue

            for regra in regras:
                self._aplicar_regra(
                    professor,
                    regra,
                )

    def _aplicar_regra(
        self,
        professor: str,
        regra: RegraRestricao,
    ) -> None:
        """
        Direciona a regra para o método correspondente.
        """
        tipo = regra.get("tipo")

        if tipo == "disponibilidade":
            horarios = regra.get("horarios")

            if horarios is None:
                raise ValueError(
                    f"A disponibilidade de {professor} "
                    "não possui horários."
                )

            self.aplicar_disponibilidade(
                professor,
                set(horarios),
            )
            return

        if tipo == "pp_base":
            minimo = regra.get("minimo", 14)
            maximo = regra.get("maximo", 16)

            self.aplicar_pp_base(
                professor,
                minimo,
                maximo,
            )
            return

        if tipo == "maximo_diario":
            maximo = regra.get("maximo", 6)

            self.aplicar_maximo_diario_professor(
                professor,
                maximo,
            )
            return

        raise ValueError(
            f"Tipo de restrição desconhecido para "
            f"{professor}: {tipo}."
        )

    def aplicar_disponibilidade(
        self,
        professor: str,
        horarios_permitidos: set[tuple[str, int]],
    ) -> None:
        """
        Impede aulas fora da disponibilidade do professor.
        """
        for dia in self.gerador.DIAS:
            for aula in self.gerador.AULAS:
                if (dia, aula) in horarios_permitidos:
                    continue

                variavel = self.gerador.obter_variavel(
                    professor,
                    dia,
                    aula,
                )

                self.modelo.add(
                    variavel == 0
                )

    def aplicar_pp_base(
        self,
        professor: str,
        minimo: int,
        maximo: int,
    ) -> None:
        """
        Define a quantidade de aulas do professor base no PP.

        O PP corresponde às aulas 1, 2, 3 e 4.
        """
        if minimo < 0:
            raise ValueError(
                "O mínimo de aulas no PP não pode ser negativo."
            )

        if maximo < minimo:
            raise ValueError(
                "O máximo de aulas no PP não pode ser "
                "menor que o mínimo."
            )

        carga_professor = self.gerador.lotacao[professor]

        if minimo > carga_professor:
            raise ValueError(
                f"O mínimo de aulas no PP de {professor} "
                "é maior que sua carga horária."
            )

        variaveis_pp = [
            self.gerador.obter_variavel(
                professor,
                dia,
                aula,
            )
            for dia in self.gerador.DIAS
            for aula in range(1, 5)
        ]

        self.modelo.add(
            sum(variaveis_pp) >= minimo
        )

        self.modelo.add(
            sum(variaveis_pp)
            <= min(maximo, carga_professor)
        )

    def aplicar_maximo_diario_professor(
        self,
        professor: str,
        maximo: int,
    ) -> None:
        """
        Aplica um máximo diário específico para um professor.
        """
        if maximo <= 0:
            raise ValueError(
                f"O máximo diário de {professor} "
                "deve ser maior que zero."
            )

        for dia in self.gerador.DIAS:
            variaveis = [
                self.gerador.obter_variavel(
                    professor,
                    dia,
                    aula,
                )
                for aula in self.gerador.AULAS
            ]

            self.modelo.add(
                sum(variaveis) <= maximo
            )