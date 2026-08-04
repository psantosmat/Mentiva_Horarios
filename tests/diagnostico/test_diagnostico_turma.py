"""
Testes do diagnóstico das turmas.
"""

from auditoria.contexto import ContextoAuditoria
from diagnostico.turma import DiagnosticoTurma


def test_detecta_turma_com_carga_incompleta() -> None:
    """
    Verifica se uma turma com menos de 35 aulas
    é identificada como gargalo.
    """

    lotacoes = {
        "5B": {
            "Wagner": 20,
            "Ivan": 10,
            "Luana": 4,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    relatorio = DiagnosticoTurma.executar(
        contexto,
    )

    assert relatorio.quantidade == 1

    item = relatorio.itens[0]

    assert item.categoria == "Turma"
    assert item.titulo == "5B"
    assert item.criticidade == 80
    assert item.impacto == "ALTO"
    assert "Déficit: 1 aula(s)." in item.descricao


def test_detecta_turma_com_carga_excedente() -> None:
    """
    Verifica se uma turma com mais de 35 aulas
    é identificada como gargalo.
    """

    lotacoes = {
        "4A": {
            "Jair": 20,
            "Ivan": 10,
            "Luana": 7,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    relatorio = DiagnosticoTurma.executar(
        contexto,
    )

    assert relatorio.quantidade == 1

    item = relatorio.itens[0]

    assert item.categoria == "Turma"
    assert item.titulo == "4A"
    assert item.criticidade == 90
    assert item.impacto == "CRÍTICO"
    assert "Excesso: 2 aula(s)." in item.descricao


def test_ignora_turma_com_carga_correta() -> None:
    """
    Verifica se uma turma com exatamente 35 aulas
    não é classificada como gargalo.
    """

    lotacoes = {
        "3A": {
            "Mareny": 20,
            "Ivan": 10,
            "Luana": 5,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    relatorio = DiagnosticoTurma.executar(
        contexto,
    )

    assert relatorio.quantidade == 0
    assert not relatorio.possui_problemas
