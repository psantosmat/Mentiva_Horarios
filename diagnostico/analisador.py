"""
Classe base para os analisadores
do módulo de diagnóstico.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from diagnostico.evidencia import Evidencia
from diagnostico.modelos import (
    DiagnosticoItem,
    RelatorioDiagnostico,
)


class AnalisadorDiagnostico(ABC):
    """
    Classe base para todos os analisadores
    do módulo de diagnóstico.
    """

    @classmethod
    def executar(
        cls,
        contexto,
    ) -> RelatorioDiagnostico:
        """
        Executa o diagnóstico retornando
        apenas o relatório textual.
        """

        relatorio, _ = cls.executar_com_evidencias(
            contexto,
        )

        return relatorio

    @classmethod
    def executar_com_evidencias(
        cls,
        contexto,
    ) -> tuple[
        RelatorioDiagnostico,
        list[Evidencia],
    ]:
        """
        Executa o diagnóstico retornando
        relatório e evidências.
        """

        relatorio = RelatorioDiagnostico()

        evidencias: list[Evidencia] = []

        for analise in cls._analisar(
            contexto,
        ):
            relatorio.adicionar(
                cls._criar_item(
                    analise,
                )
            )

            evidencias.append(
                cls._criar_evidencia(
                    analise,
                )
            )

        relatorio.ordenar()

        cls._adicionar_informacoes(
            relatorio,
            contexto,
        )

        return (
            relatorio,
            evidencias,
        )

    @classmethod
    @abstractmethod
    def _analisar(
        cls,
        contexto,
    ):
        """
        Produz as análises estruturadas.
        """

    @staticmethod
    @abstractmethod
    def _criar_item(
        analise,
    ) -> DiagnosticoItem:
        """
        Converte a análise em
        DiagnosticoItem.
        """

    @staticmethod
    @abstractmethod
    def _criar_evidencia(
        analise,
    ) -> Evidencia:
        """
        Converte a análise em Evidencia.
        """

    @classmethod
    def _adicionar_informacoes(
        cls,
        relatorio: RelatorioDiagnostico,
        contexto,
    ) -> None:
        """
        Permite que subclasses adicionem
        informações extras ao relatório.
        """
        return
