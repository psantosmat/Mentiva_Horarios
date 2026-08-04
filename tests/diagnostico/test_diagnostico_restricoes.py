"""
Testes do diagnóstico das restrições.
"""

from unittest.mock import patch

from auditoria.contexto import ContextoAuditoria
from diagnostico.restricoes import DiagnosticoRestricoes


def test_detecta_disponibilidade_sem_margem() -> None:
    """
    Verifica se uma disponibilidade exatamente igual
    à carga semanal é classificada como gargalo.
    """

    # Arrange
    lotacoes = {
        "5B": {
            "Luana": 10,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    restricoes = {
        "Luana": [
            {
                "tipo": "disponibilidade",
                "horarios": {
                    ("SEG", 1),
                    ("SEG", 2),
                    ("TER", 1),
                    ("TER", 2),
                    ("QUA", 1),
                    ("QUA", 2),
                    ("QUI", 1),
                    ("QUI", 2),
                    ("SEX", 1),
                    ("SEX", 2),
                },
            }
        ]
    }

    # Act
    with patch(
        "auditoria.consulta_restricoes." "RestricaoRepository.listar",
        return_value=restricoes,
    ):
        relatorio = DiagnosticoRestricoes.executar(
            contexto,
        )

    # Assert
    assert relatorio.quantidade == 1

    item = relatorio.itens[0]

    assert item.categoria == "Restrição"
    assert item.titulo == "Luana — disponibilidade"
    assert item.criticidade == 90
    assert item.impacto == "CRÍTICO"
    assert "sem margem para combinações alternativas" in item.descricao


def test_detecta_limite_pp_invalido() -> None:
    """
    Verifica se um limite mínimo de PP maior
    que o máximo é identificado.
    """

    # Arrange
    lotacoes = {
        "5A": {
            "Reginaldo": 8,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    restricoes = {
        "Reginaldo": [
            {
                "tipo": "pp_base",
                "minimo": 8,
                "maximo": 4,
            }
        ]
    }

    # Act
    with patch(
        "auditoria.consulta_restricoes." "RestricaoRepository.listar",
        return_value=restricoes,
    ):
        relatorio = DiagnosticoRestricoes.executar(
            contexto,
        )

    # Assert
    assert relatorio.quantidade == 1

    item = relatorio.itens[0]

    assert item.categoria == "Restrição"
    assert item.titulo == "Reginaldo — limite de PP"
    assert item.criticidade == 100
    assert item.impacto == "CRÍTICO"
    assert "O mínimo de PP é maior que o máximo permitido." in item.descricao


def test_detecta_maximo_diario_insuficiente() -> None:
    """
    Verifica se o máximo diário produz uma capacidade
    semanal inferior à carga do professor.
    """

    # Arrange
    lotacoes = {
        "2A": {
            "Wagner": 30,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    restricoes = {
        "Wagner": [
            {
                "tipo": "maximo_diario",
                "maximo": 5,
            }
        ]
    }

    # Act
    with patch(
        "auditoria.consulta_restricoes." "RestricaoRepository.listar",
        return_value=restricoes,
    ):
        relatorio = DiagnosticoRestricoes.executar(
            contexto,
        )

    # Assert
    assert relatorio.quantidade == 1

    item = relatorio.itens[0]

    assert item.categoria == "Restrição"
    assert item.titulo == "Wagner — máximo diário"
    assert item.criticidade == 100
    assert item.impacto == "CRÍTICO"
    assert "Capacidade semanal teórica: 25 aula(s)." in item.descricao
    assert "Margem semanal teórica: -5 aula(s)." in item.descricao


def test_ignora_restricao_com_margem_suficiente() -> None:
    """
    Verifica se uma restrição não crítica
    não gera item no relatório.
    """

    # Arrange
    lotacoes = {
        "3A": {
            "Ivan": 5,
        },
    }

    contexto = ContextoAuditoria.criar(
        lotacoes=lotacoes,
    )

    restricoes = {
        "Ivan": [
            {
                "tipo": "disponibilidade",
                "horarios": {
                    ("SEG", 1),
                    ("SEG", 2),
                    ("SEG", 3),
                    ("TER", 1),
                    ("TER", 2),
                    ("TER", 3),
                    ("QUA", 1),
                    ("QUA", 2),
                    ("QUA", 3),
                    ("QUI", 1),
                    ("QUI", 2),
                    ("QUI", 3),
                    ("SEX", 1),
                    ("SEX", 2),
                    ("SEX", 3),
                },
            }
        ]
    }

    # Act
    with patch(
        "auditoria.consulta_restricoes." "RestricaoRepository.listar",
        return_value=restricoes,
    ):
        relatorio = DiagnosticoRestricoes.executar(
            contexto,
        )

    # Assert
    assert relatorio.quantidade == 0
    assert not relatorio.possui_problemas
