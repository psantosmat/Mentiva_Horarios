"""
Agrupa evidências por entidade.
"""

from __future__ import annotations

from diagnostico.coletor_evidencias import (
    ColetorEvidencias,
)
from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import (
    GrupoEntidade,
)


class AgrupadorEntidades:
    """
    Constrói objetos GrupoEntidade
    a partir das evidências produzidas
    pelos diagnósticos.
    """

    @classmethod
    def agrupar(
        cls,
        evidencias: list[Evidencia],
    ) -> list[GrupoEntidade]:
        """
        Agrupa todas as evidências
        por entidade.
        """

        grupos = ColetorEvidencias.agrupar_por_entidade(
            evidencias,
        )

        resultado: list[GrupoEntidade] = []

        for entidade in sorted(
            grupos,
        ):
            grupo = GrupoEntidade(
                entidade=entidade,
            )

            for evidencia in grupos[entidade]:
                grupo.adicionar(
                    evidencia,
                )

            resultado.append(
                grupo,
            )

        return resultado
