"""
Testes do motor de diagnóstico.
"""

from auditoria.contexto import ContextoAuditoria
from diagnostico import MotorDiagnostico
from diagnostico.formatador import FormatadorDiagnostico


def test_motor_diagnostico_formata_relatorio() -> None:
    """
    Verifica se o motor executa o diagnóstico
    e produz um relatório textual válido.
    """

    lotacoes = {
        "5B": {
            "Wagner": 30,
            "Ivan": 5,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    motor = MotorDiagnostico(
        contexto,
    )

    relatorio = motor.executar()

    texto = FormatadorDiagnostico.formatar(
        relatorio,
    )

    assert relatorio is not None
    assert isinstance(relatorio.itens, list)
    assert isinstance(texto, str)
    assert texto.strip() != ""
    assert "RESUMO DO DIAGNÓSTICO" in texto
