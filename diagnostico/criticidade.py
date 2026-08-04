"""
Regras de cálculo da criticidade
dos itens de diagnóstico.
"""

from __future__ import annotations


class CalculadoraCriticidade:
    """
    Calcula o nível de criticidade
    dos problemas encontrados.
    """

    @staticmethod
    def calcular_por_utilizacao(
        carga: int,
        disponibilidade: int,
    ) -> int:
        """
        Calcula a criticidade com base na relação
        entre carga e disponibilidade.
        """

        if carga < 0:
            raise ValueError("A carga não pode ser negativa.")

        if disponibilidade < 0:
            raise ValueError("A disponibilidade não pode ser negativa.")

        if disponibilidade == 0:
            return 100 if carga > 0 else 0

        utilizacao = (carga / disponibilidade) * 100

        if utilizacao > 100:
            return 100

        if utilizacao >= 95:
            return 90

        if utilizacao >= 85:
            return 75

        if utilizacao >= 70:
            return 55

        if utilizacao >= 50:
            return 35

        return 15

    @staticmethod
    def calcular_por_deficit(
        deficit: int,
    ) -> int:
        """
        Calcula a criticidade com base
        no déficit de horários.
        """

        if deficit < 0:
            raise ValueError("O déficit não pode ser negativo.")

        if deficit == 0:
            return 0

        if deficit == 1:
            return 80

        if deficit == 2:
            return 90

        return 100

    @classmethod
    def calcular_professor(
        cls,
        carga: int,
        disponibilidade: int,
    ) -> int:
        """
        Calcula a criticidade geral
        de um professor.
        """

        deficit = max(
            0,
            carga - disponibilidade,
        )

        criticidade_utilizacao = cls.calcular_por_utilizacao(
            carga=carga,
            disponibilidade=disponibilidade,
        )

        criticidade_deficit = cls.calcular_por_deficit(
            deficit,
        )

        return max(
            criticidade_utilizacao,
            criticidade_deficit,
        )

    @staticmethod
    def definir_impacto(
        criticidade: int,
    ) -> str:
        """
        Define o impacto textual de acordo
        com o nível de criticidade.
        """

        if not 0 <= criticidade <= 100:
            raise ValueError("A criticidade deve estar " "entre 0 e 100.")

        if criticidade >= 90:
            return "CRÍTICO"

        if criticidade >= 70:
            return "ALTO"

        if criticidade >= 40:
            return "MÉDIO"

        return "BAIXO"
