"""
Testes da classe base dos analisadores.
"""

from diagnostico.analisador import (
    AnalisadorDiagnostico,
)
from diagnostico.evidencia import Evidencia
from diagnostico.modelos import (
    DiagnosticoItem,
)


class AnaliseTeste:

    def __init__(
        self,
        valor: int,
    ):
        self.valor = valor


class AnalisadorTeste(
    AnalisadorDiagnostico,
):

    @classmethod
    def _analisar(
        cls,
        contexto,
    ):
        return [
            AnaliseTeste(1),
            AnaliseTeste(2),
        ]

    @staticmethod
    def _criar_item(
        analise,
    ):
        return DiagnosticoItem(
            categoria="Teste",
            titulo=f"Item {analise.valor}",
            descricao="Descrição",
            criticidade=50,
            impacto="MÉDIO",
            sugestoes=[],
        )

    @staticmethod
    def _criar_evidencia(
        analise,
    ):
        return Evidencia(
            categoria="Teste",
            entidade=f"Entidade {analise.valor}",
            tipo="Teste",
            descricao="Descrição",
            criticidade=50,
        )


def test_executar_com_evidencias():

    relatorio, evidencias = AnalisadorTeste.executar_com_evidencias(
        None,
    )

    assert len(relatorio.itens) == 2

    assert len(evidencias) == 2


def test_executar():

    relatorio = AnalisadorTeste.executar(
        None,
    )

    assert len(relatorio.itens) == 2
