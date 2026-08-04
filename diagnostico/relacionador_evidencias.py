"""
Orquestra todos os relacionadores
utilizados pelo Motor de Explicação.
"""

from __future__ import annotations

from diagnostico.grupo_entidade import GrupoEntidade
from diagnostico.relacionadores import (
    ProfessorRelacionador,
)


class RelacionadorEvidencias:
    """
    Coordena todos os relacionadores
    registrados no sistema.
    """

    @classmethod
    def executar(
        cls,
        grupos: list[GrupoEntidade],
    ) -> list[GrupoEntidade]:
        """
        Executa todos os relacionadores.
        """

        ProfessorRelacionador.executar(
            grupos,
        )

        return grupos
