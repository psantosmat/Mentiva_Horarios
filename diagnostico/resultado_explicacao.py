"""
Resultado produzido pelo Motor de Explicação.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from diagnostico.arvore_causa import ArvoreCausa
from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import GrupoEntidade


@dataclass(slots=True)
class ResultadoExplicacao:
    """
    Representa o resultado completo da
    explicação produzida pelo Mentiva.
    """

    evidencias: list[Evidencia] = field(
        default_factory=list,
    )

    grupos: list[GrupoEntidade] = field(
        default_factory=list,
    )

    causa_raiz: GrupoEntidade | None = None

    arvore: ArvoreCausa = field(
        default_factory=ArvoreCausa,
    )

    @property
    def total_evidencias(
        self,
    ) -> int:
        """
        Quantidade de evidências.
        """

        return len(
            self.evidencias,
        )

    @property
    def total_grupos(
        self,
    ) -> int:
        """
        Quantidade de grupos.
        """

        return len(
            self.grupos,
        )

    @property
    def possui_causa_raiz(
        self,
    ) -> bool:
        """
        Indica se existe uma causa raiz.
        """

        return self.causa_raiz is not None

    @property
    def criticidade_maxima(
        self,
    ) -> int:
        """
        Retorna a criticidade da causa raiz.
        """

        if self.causa_raiz is None:
            return 0

        return self.causa_raiz.criticidade_maxima
