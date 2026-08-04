"""
Utilitários compartilhados do módulo de diagnóstico.
"""

from __future__ import annotations

from diagnostico.criticidade import CalculadoraCriticidade
from diagnostico.modelos import DiagnosticoItem


class DiagnosticoUtil:
    """
    Métodos auxiliares utilizados pelos
    diagnósticos especializados.
    """

    @staticmethod
    def criar_item(
        *,
        categoria: str,
        titulo: str,
        descricao: str,
        criticidade: int,
        sugestoes: list[str] | None = None,
    ) -> DiagnosticoItem:
        """
        Cria um DiagnosticoItem calculando
        automaticamente o impacto.
        """

        return DiagnosticoItem(
            categoria=categoria,
            titulo=titulo,
            descricao=descricao,
            criticidade=criticidade,
            impacto=CalculadoraCriticidade.definir_impacto(
                criticidade,
            ),
            sugestoes=sugestoes or [],
        )

    @staticmethod
    def percentual(
        parte: int,
        total: int,
    ) -> float:
        """
        Calcula um percentual.
        """

        if total <= 0:
            return 0.0

        return (parte / total) * 100

    @staticmethod
    def diferenca(
        esperado: int,
        atual: int,
    ) -> int:
        """
        Retorna a diferença entre o valor
        esperado e o atual.
        """

        return atual - esperado
