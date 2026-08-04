"""
Coleta e organiza evidências produzidas
pelos diagnósticos.
"""

from __future__ import annotations

from collections import defaultdict

from diagnostico.evidencia import Evidencia


class ColetorEvidencias:
    """
    Responsável por organizar as evidências
    produzidas pelos diagnósticos.
    """

    @classmethod
    def agrupar_por_entidade(
        cls,
        evidencias: list[Evidencia],
    ) -> dict[str, list[Evidencia]]:
        """
        Agrupa todas as evidências
        pela entidade analisada.
        """

        grupos: defaultdict[
            str,
            list[Evidencia],
        ] = defaultdict(list)

        for evidencia in evidencias:
            grupos[evidencia.entidade].append(
                evidencia,
            )

        return dict(
            grupos,
        )
