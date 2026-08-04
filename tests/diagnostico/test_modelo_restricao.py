"""
Testes do modelo de análise
das restrições.
"""

from diagnostico.modelo_restricao import (
    AnaliseRestricao,
)


def test_cria_modelo():

    analise = AnaliseRestricao(
        professor="Wagner",
        tipo="Disponibilidade",
        criticidade=90,
        impacto="ALTO",
        descricao="Professor sem margem.",
    )

    assert analise.professor == "Wagner"

    assert analise.tipo == "Disponibilidade"

    assert analise.criticidade == 90

    assert analise.impacto == "ALTO"

    assert analise.sugestoes == []

    assert analise.metadados == {}

    assert analise.titulo == ("Wagner — Disponibilidade")


def test_modelo_aceita_metadados():

    analise = AnaliseRestricao(
        professor="Ivan",
        tipo="PP",
        criticidade=100,
        impacto="CRÍTICO",
        descricao="Limite inválido.",
        sugestoes=[
            "Corrigir PP.",
        ],
        metadados={
            "minimo": 8,
            "maximo": 4,
        },
    )

    assert analise.metadados["minimo"] == 8

    assert analise.metadados["maximo"] == 4

    assert analise.sugestoes == [
        "Corrigir PP.",
    ]
