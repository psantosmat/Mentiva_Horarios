"""
Aplicação das restrições obrigatórias do solver da escola.

Este módulo concentra todas as hard constraints do
GeradorEscola.
"""

from typing import Any

from repository.restricao_repository import (
    RestricaoRepository,
)


RegraRestricao = dict[str, Any]


class AplicadorRestricoesEscola:
    """
    Aplica todas as restrições obrigatórias ao modelo
    da escola inteira.
    """

    def __init__(self, gerador) -> None:
        self.gerador = gerador
        self.modelo = gerador.modelo

    def aplicar(self) -> None:
        """
        Aplica as restrições da escola.
        """
        self.gerador.adicionar_uma_aula_por_horario()
        self.gerador.adicionar_cargas_horarias()

        self.aplicar_restricoes_cadastradas()

    def aplicar_restricoes_cadastradas(self) -> None:
        restricoes = RestricaoRepository.listar()

        professores_teste = [
            "Auxiliadora",
            "Mara",
            "Cristiana",
            "Wagner",
            "Mareny",
            "Arielly",
            "Jair",
            "Célia",
            "Mari",
            "Crispim",
            "Ademildo",
            "Alessandra",
            "Ana Paula",
            "Dulcina",
            "Elvis",
            "Emilene",
            "Gisélica",
        ]

        for professor in professores_teste:
            for regra in restricoes.get(professor, []):
                self._aplicar_regra(professor, regra)

        # Teste apenas uma regra da Helena

        regras_helena = restricoes.get("Helena", [])

        for regra in regras_helena:
            print("REGRA HELENA:", regra)

    def professor_esta_lotado(
        self,
        professor: str,
    ) -> bool:
        """
        Verifica se o professor possui lotação em alguma turma.
        """
        return any(
            professor in lotacao
            for lotacao in self.gerador.lotacoes.values()
        )

    def obter_turma_base(
        self,
        professor: str,
    ) -> str:
        """
        Identifica a turma-base do professor.

        A turma-base é aquela em que o professor possui
        a maior carga horária.
        """
        cargas = {
            turma: lotacao[professor]
            for turma, lotacao in self.gerador.lotacoes.items()
            if professor in lotacao
        }

        if not cargas:
            raise ValueError(
                f"O professor {professor} não possui lotação."
            )

        maior_carga = max(cargas.values())

        turmas_principais = [
            turma
            for turma, carga in cargas.items()
            if carga == maior_carga
        ]

        if len(turmas_principais) > 1:
            raise ValueError(
                f"Não foi possível identificar uma turma-base "
                f"única para {professor}. Turmas com carga "
                f"máxima: {turmas_principais}."
            )

        return turmas_principais[0]

    def _aplicar_regra(
        self,
        professor: str,
        regra: RegraRestricao,
    ) -> None:
        """
        Direciona cada regra para o método correspondente.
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
        Impede o professor de receber aulas fora dos
        horários permitidos.

        A regra é aplicada em todas as turmas nas quais
        o professor possui lotação.
        """
        for turma, lotacao in self.gerador.lotacoes.items():
            if professor not in lotacao:
                continue

            for dia in self.gerador.DIAS:
                for aula in self.gerador.AULAS:
                    if (dia, aula) in horarios_permitidos:
                        continue

                    variavel = self.gerador.variaveis[
                        (
                            turma,
                            professor,
                            dia,
                            aula,
                        )
                    ]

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
        Define a quantidade de aulas do professor-base no PP.

        São consideradas somente as aulas da turma-base.
        O PP corresponde às aulas 1, 2, 3 e 4.
        """
        if minimo < 0:
            raise ValueError(
                f"O mínimo de aulas no PP de {professor} "
                "não pode ser negativo."
            )

        if maximo < minimo:
            raise ValueError(
                f"O máximo de aulas no PP de {professor} "
                "não pode ser menor que o mínimo."
            )

        turma_base = self.obter_turma_base(professor)

        carga_base = self.gerador.lotacoes[
            turma_base
        ][professor]

        if minimo > carga_base:
            raise ValueError(
                f"O mínimo de aulas no PP de {professor} "
                f"é maior que sua carga na turma-base "
                f"{turma_base}."
            )

        variaveis_pp = [
            self.gerador.variaveis[
                (
                    turma_base,
                    professor,
                    dia,
                    aula,
                )
            ]
            for dia in self.gerador.DIAS
            for aula in range(1, 5)
        ]

        self.modelo.add(
            sum(variaveis_pp) >= minimo
        )

        self.modelo.add(
            sum(variaveis_pp)
            <= min(maximo, carga_base)
        )

    def aplicar_maximo_diario_professor(
        self,
        professor: str,
        maximo: int,
    ) -> None:
        """
        Aplica um máximo diário específico para um professor,
        considerando todas as turmas em que ele atua.
        """
        if maximo <= 0:
            raise ValueError(
                f"O máximo diário de {professor} "
                "deve ser maior que zero."
            )

        for dia in self.gerador.DIAS:
            variaveis = [
                self.gerador.variaveis[
                    (
                        turma,
                        professor,
                        dia,
                        aula,
                    )
                ]
                for turma, lotacao in self.gerador.lotacoes.items()
                if professor in lotacao
                for aula in self.gerador.AULAS
            ]

            if variaveis:
                self.modelo.add(
                    sum(variaveis) <= maximo
                )