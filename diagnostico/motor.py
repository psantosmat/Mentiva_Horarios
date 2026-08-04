"""
Motor principal do diagnóstico.
"""

from __future__ import annotations

from collections.abc import Callable

from auditoria.contexto import ContextoAuditoria
from diagnostico.modelos import RelatorioDiagnostico
from diagnostico.professor import DiagnosticoProfessor
from diagnostico.restricoes import DiagnosticoRestricoes
from diagnostico.turma import DiagnosticoTurma


class MotorDiagnostico:
    """
    Coordena a execução dos diagnósticos
    especializados do modelo.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ) -> None:
        self._contexto = contexto

    def executar(
        self,
    ) -> RelatorioDiagnostico:
        """
        Executa todos os diagnósticos registrados
        e consolida os resultados.
        """

        relatorio = RelatorioDiagnostico()

        diagnosticos: tuple[
            Callable[
                [ContextoAuditoria],
                RelatorioDiagnostico,
            ],
            ...,
        ] = (
            DiagnosticoProfessor.executar,
            DiagnosticoTurma.executar,
            DiagnosticoRestricoes.executar,
        )

        for executar_diagnostico in diagnosticos:
            relatorio_parcial = executar_diagnostico(
                self._contexto,
            )

            self._agregar_relatorio(
                destino=relatorio,
                origem=relatorio_parcial,
            )

        relatorio.ordenar()

        relatorio.adicionar_informacao(
            ("Diagnóstico geral concluído com " f"{relatorio.quantidade} item(ns).")
        )

        return relatorio

    @staticmethod
    def _agregar_relatorio(
        destino: RelatorioDiagnostico,
        origem: RelatorioDiagnostico,
    ) -> None:
        """
        Agrega os itens e as informações
        de um relatório parcial.
        """

        destino.estender(
            origem.itens,
        )

        for informacao in origem.informacoes:
            destino.adicionar_informacao(
                informacao,
            )
