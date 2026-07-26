"""
Penalizações do gerador de horários da escola inteira.

Este módulo concentrará as soft constraints utilizadas
para melhorar a qualidade pedagógica da grade completa.
"""

from typing import Any


class AplicadorPenalidadesEscola:
    """
    Cria e registra as penalizações da grade da escola.
    """

    def __init__(
        self,
        gerador: Any,
        objetivo: Any,
    ) -> None:
        self.gerador = gerador
        self.modelo = gerador.modelo
        self.objetivo = objetivo

    def aplicar(self) -> None:
        """
        Aplica todas as soft constraints da escola.

        Nesta primeira etapa, nenhuma penalização é
        adicionada. A classe apenas prepara a arquitetura
        para os critérios da Sprint I2.4.
        """
        return
