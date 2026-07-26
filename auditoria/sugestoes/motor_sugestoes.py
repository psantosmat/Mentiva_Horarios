"""
Motor de Sugestões Inteligentes.
"""

from auditoria.conflitos.modelos import (
    DiagnosticoConflito,
)

from .heuristicas import HeuristicasSugestoes
from .modelos import Sugestao


class MotorSugestoes:
    """
    Gera sugestões a partir de um diagnóstico.
    """

    @staticmethod
    def gerar(
        diagnostico: DiagnosticoConflito,
    ) -> list[Sugestao]:
        """
        Gera sugestões consolidadas
        e ordenadas.
        """

        sugestoes: list[Sugestao] = []

        descricoes = set()

        for motivo in diagnostico.bloqueios:

            for sugestao in HeuristicasSugestoes.gerar(
                motivo
            ):

                if sugestao.descricao in descricoes:
                    continue

                descricoes.add(
                    sugestao.descricao
                )

                sugestoes.append(
                    sugestao
                )

        from .priorizacao import (
            PriorizadorSugestoes,
        )

        return PriorizadorSugestoes.ordenar(
            sugestoes
        )