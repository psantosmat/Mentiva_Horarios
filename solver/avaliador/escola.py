"""
Avaliador global da escola.
"""

from .avaliador import AvaliadorHorario


class AvaliadorEscola:
    """
    Avalia indicadores considerando todas as
    turmas da escola simultaneamente.
    """

    def __init__(
        self,
        grades: dict,
        lotacoes: dict | None = None,
    ) -> None:

        self.grades = grades
        self.lotacoes = lotacoes or {}

    @property
    def turmas(self) -> list[str]:
        """
        Retorna as turmas ordenadas.
        """

        return sorted(self.grades.keys())

    def quantidade_turmas(self) -> int:
        """
        Retorna o número de turmas avaliadas.
        """

        return len(self.grades)

    def quantidade_aulas(self) -> int:
        """
        Retorna o total de aulas existentes
        em todas as turmas.
        """

        total = 0

        for grade in self.grades.values():
            for aulas_dia in grade.values():
                total += len(aulas_dia)

        return total

    def media_aulas_por_turma(self) -> float:
        """
        Retorna a média de aulas por turma.
        """

        if not self.grades:
            return 0.0

        return self.quantidade_aulas() / self.quantidade_turmas()

    def avaliadores(
        self,
    ) -> dict[str, AvaliadorHorario]:
        """
        Retorna um avaliador para cada turma.
        """

        resultado: dict[
            str,
            AvaliadorHorario,
        ] = {}

        for turma in self.turmas:
            resultado[turma] = AvaliadorHorario(
                grade=self.grades[turma],
                lotacao=self.lotacoes.get(
                    turma,
                    {},
                ),
            )

        return resultado

    def ranking_turmas(self) -> list[tuple[str, int]]:
        """
        Retorna as turmas ordenadas pela
        pontuação de qualidade.
        """

        ranking = []

        for turma, avaliador in self.avaliadores().items():
            ranking.append(
                (
                    turma,
                    avaliador.pontuacao(),
                )
            )

        ranking.sort(
            key=lambda item: (
                item[1],
                item[0],
            )
        )

        return ranking

    def melhor_turma(self) -> tuple[str, int] | None:
        """
        Retorna a turma com a melhor
        pontuação da escola.
        """

        ranking = self.ranking_turmas()

        if not ranking:
            return None

        return ranking[0]

    def pior_turma(self) -> tuple[str, int] | None:
        """
        Retorna a turma com a pior
        pontuação da escola.
        """

        ranking = self.ranking_turmas()

        if not ranking:
            return None

        return ranking[-1]

    def diagnostico(self) -> dict:
        """
        Retorna um diagnóstico global
        da qualidade do horário.
        """

        melhor = self.melhor_turma()
        pior = self.pior_turma()

        return {
            "melhor_turma": melhor,
            "pior_turma": pior,
            "aulas_isoladas": (self.total_aulas_isoladas()),
            "interrupcoes": (self.total_interrupcoes()),
            "trocas_professor": (self.total_trocas_professor()),
            "pontuacao": (self.pontuacao_total()),
            "mensagem": self.mensagem_diagnostico(),
        }

    def mensagem_diagnostico(self) -> str:
        """
        Retorna uma mensagem textual com o
        principal ponto de atenção do horário.
        """

        indicadores = {
            "aulas isoladas": (
                self.total_aulas_isoladas()
            ),
            "interrupções": (
                self.total_interrupcoes()
            ),
            "trocas de professor": (
                self.total_trocas_professor()
            ),
        }

        principal = max(
            indicadores,
            key=indicadores.get,
        )

        return (
            "O principal ponto de atenção "
            f"do horário são as {principal}."
        )

    def total_aulas_isoladas(self) -> int:
        """
        Retorna o total de aulas isoladas
        em todas as turmas.
        """

        total = 0

        for avaliador in self.avaliadores().values():
            total += avaliador.contar_aulas_isoladas()

        return total

    def total_interrupcoes(self) -> int:
        """
        Retorna o total de interrupções
        em todas as turmas.
        """

        total = 0

        for avaliador in self.avaliadores().values():
            total += avaliador.contar_interrupcoes()

        return total

    def total_trocas_professor(self) -> int:
        """
        Retorna o total de trocas de professor
        em todas as turmas.
        """

        total = 0

        for avaliador in self.avaliadores().values():
            total += avaliador.contar_trocas_professor()

        return total

    def pontuacao_total(self) -> int:
        """
        Retorna a pontuação total de qualidade
        do horário de todas as turmas.
        """

        total = 0

        for avaliador in self.avaliadores().values():
            total += avaliador.pontuacao()

        return total

    def media_aulas_isoladas(self) -> float:
        """
        Retorna a média de aulas isoladas
        por turma.
        """

        if self.quantidade_turmas() == 0:
            return 0.0

        return (
            self.total_aulas_isoladas()
            / self.quantidade_turmas()
        )

    def media_interrupcoes(self) -> float:
        """
        Retorna a média de interrupções
        por turma.
        """

        if self.quantidade_turmas() == 0:
            return 0.0

        return (
            self.total_interrupcoes()
            / self.quantidade_turmas()
        )

    def media_trocas_professor(self) -> float:
        """
        Retorna a média de trocas de professor
        por turma.
        """

        if self.quantidade_turmas() == 0:
            return 0.0

        return (
            self.total_trocas_professor()
            / self.quantidade_turmas()
        )

    def resumo(self) -> dict:
        """
        Retorna o resumo global de qualidade
        do horário da escola.
        """

        return {
            "quantidade_turmas": self.quantidade_turmas(),
            "quantidade_aulas": self.quantidade_aulas(),
            "media_aulas_por_turma": (self.media_aulas_por_turma()),
            "aulas_isoladas": (self.total_aulas_isoladas()),
            "media_aulas_isoladas": (self.media_aulas_isoladas()),
            "interrupcoes": (self.total_interrupcoes()),
            "media_interrupcoes": (self.media_interrupcoes()),
            "trocas_professor": (self.total_trocas_professor()),
            "media_trocas_professor": (self.media_trocas_professor()),
            "pontuacao": self.pontuacao_total(),
        }
