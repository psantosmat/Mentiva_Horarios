"""
Identificação da principal causa raiz
do modelo de horários.
"""

from __future__ import annotations

from diagnostico.grupo_entidade import GrupoEntidade


class IdentificadorCausaRaiz:
    """
    Identifica o grupo mais crítico
    do modelo.
    """

    @classmethod
    def identificar(
        cls,
        grupos: list[GrupoEntidade],
    ) -> GrupoEntidade | None:
        """
        Retorna o grupo mais crítico.

        Nesta primeira versão, utiliza
        apenas a criticidade máxima.
        """

        if not grupos:
            return None

        return max(
            grupos,
            key=lambda grupo: (
                grupo.criticidade_maxima,
                grupo.quantidade_relacionamentos,
                grupo.quantidade_dependencias,
            ),
        )
