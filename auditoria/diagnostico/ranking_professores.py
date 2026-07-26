"""
Ranking inteligente de professores.
"""

from __future__ import annotations

from auditoria.contexto import ContextoAuditoria

from .diagnostico_professor import (
    DiagnosticoProfessor,
)
from .estatisticas import (
    EstatisticasDiagnostico,
)
from .modelos import (
    ItemRankingProfessor,
)


class RankingProfessores:
    """
    Gera um ranking dos professores de acordo
    com a dificuldade de alocação.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ) -> None:

        self.contexto = contexto

        self.diagnostico = DiagnosticoProfessor(contexto)

    def gerar(self) -> list[ItemRankingProfessor]:

        ranking: list[ItemRankingProfessor] = []

        for turma, lotacao in self.contexto.lotacoes.items():

            for professor in lotacao:

                diagnostico = self.diagnostico.gerar(
                    professor,
                    turma,
                )

                estatisticas = EstatisticasDiagnostico(diagnostico)

                ranking.append(
                    ItemRankingProfessor(
                        professor=professor,
                        turma=turma,
                        indice_viabilidade=(estatisticas.indice_viabilidade),
                        classificacao=(estatisticas.classificacao_viabilidade),
                        carga_necessaria=(diagnostico.carga_necessaria),
                        carga_alocada=(diagnostico.carga_alocada),
                        carga_restante=(diagnostico.carga_restante),
                        posicoes_livres=(estatisticas.total_livres),
                        posicoes_bloqueadas=(estatisticas.total_bloqueadas),
                    )
                )

        ranking.sort(
            key=lambda item: (
                item.indice_viabilidade,
                item.posicoes_livres,
            )
        )

        return ranking
