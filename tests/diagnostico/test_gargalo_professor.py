"""
Testes do analisador de gargalos dos professores.
"""

from auditoria.contexto import ContextoAuditoria
from services.lotacao_service import LotacaoService
from solver.diagnostico import (
    AnalisadorGargaloProfessor,
)


def test_analisar_gargalos_professores():
    """
    Verifica se o analisador retorna um
    DiagnosticoSolver válido.
    """

    lotacoes = LotacaoService().obter_lotacoes_para_geracao()

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    diagnostico = AnalisadorGargaloProfessor.analisar(
        contexto,
    )

    assert diagnostico is not None

    assert hasattr(
        diagnostico,
        "gargalos",
    )

    assert isinstance(
        diagnostico.gargalos,
        list,
    )

    for gargalo in diagnostico.gargalos:

        assert gargalo.tipo == "Professor"

        assert gargalo.titulo != ""

        assert gargalo.criticidade >= 0

        assert isinstance(
            gargalo.sugestoes,
            list,
        )
