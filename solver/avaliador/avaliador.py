"""
Avaliador de qualidade da grade de uma turma.
"""
from .diagnostico import montar_diagnostico
from .indicadores import contar_aulas_isoladas
from .indicadores import contar_interrupcoes
from .indicadores import contar_trocas_professor


class AvaliadorHorario:
    """
    Coordena o cálculo dos indicadores de qualidade
    de uma grade semanal.
    """

    def __init__(
        self,
        grade: dict,
        lotacao: dict | None = None,
    ) -> None:

        self.grade = grade
        self.lotacao = lotacao or {}

        self.ocorrencias = {
            "aulas_isoladas": [],
            "interrupcoes": [],
        }

    def contar_aulas_isoladas(self) -> int:
        """
        Conta aulas isoladas e atualiza as ocorrências.
        """

        total, ocorrencias = contar_aulas_isoladas(self.grade)

        self.ocorrencias["aulas_isoladas"] = ocorrencias

        return total

    def contar_interrupcoes(self) -> int:
        """
        Conta interrupções e atualiza as ocorrências.
        """

        total, ocorrencias = contar_interrupcoes(self.grade)

        self.ocorrencias["interrupcoes"] = ocorrencias

        return total

    def contar_trocas_professor(self) -> int:
        """
        Conta trocas de professor entre aulas consecutivas.
        """

        return contar_trocas_professor(self.grade)

    def pontuacao(self) -> int:
        """
        Calcula a pontuação total da grade.
        """

        aulas_isoladas = self.contar_aulas_isoladas()
        interrupcoes = self.contar_interrupcoes()
        trocas_professor = self.contar_trocas_professor()

        return aulas_isoladas + interrupcoes + trocas_professor

    def resumo(self) -> dict:
        """
        Retorna um resumo dos indicadores da grade.
        """

        aulas_isoladas = self.contar_aulas_isoladas()
        interrupcoes = self.contar_interrupcoes()
        trocas_professor = self.contar_trocas_professor()

        return {
            "aulas_isoladas": aulas_isoladas,
            "interrupcoes": interrupcoes,
            "trocas_professor": trocas_professor,
            "pontuacao": (aulas_isoladas + interrupcoes + trocas_professor),
        }

    def diagnostico(self) -> dict:
        """
        Retorna o resumo e as ocorrências detalhadas.
        """

        resumo = self.resumo()

        return montar_diagnostico(
            resumo=resumo,
            ocorrencias=self.ocorrencias,
        )
