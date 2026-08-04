"""
Testes da árvore de causa.
"""

from diagnostico.arvore_causa import (
    ArvoreCausa,
    ConstrutorArvoreCausa,
    NoCausa,
)
from diagnostico.evidencia import Evidencia

def test_no_causa_adiciona_filhos() -> None:
    """
    Verifica se um nó aceita filhos.
    """

    # Arrange
    pai = NoCausa(
        titulo="Professor",
        descricao="Wagner",
        categoria="Professor",
        criticidade=90,
    )

    filho = NoCausa(
        titulo="Turma",
        descricao="2B",
        categoria="Turma",
        criticidade=80,
    )

    # Act
    pai.adicionar_filho(
        filho,
    )

    # Assert
    assert pai.possui_filhos
    assert len(pai.filhos) == 1
    assert pai.filhos[0] is filho


def test_arvore_ordena_por_criticidade() -> None:
    """
    Verifica se as causas principais
    são ordenadas pela criticidade.
    """

    # Arrange
    arvore = ArvoreCausa()

    baixo = NoCausa(
        titulo="Baixo",
        descricao="Causa de baixa criticidade.",
        categoria="Teste",
        criticidade=40,
    )

    alto = NoCausa(
        titulo="Alto",
        descricao="Causa de alta criticidade.",
        categoria="Teste",
        criticidade=90,
    )

    # Act
    arvore.adicionar_raiz(
        baixo,
    )

    arvore.adicionar_raiz(
        alto,
    )

    arvore.ordenar()

    # Assert
    assert arvore.raizes[0].titulo == "Alto"
    assert arvore.raizes[1].titulo == "Baixo"


def test_construtor_cria_arvore() -> None:
    """
    Verifica a conversão de DiagnosticoItem
    em árvore de causas.
    """

    # Arrange
    evidencia = Evidencia(
        categoria="Professor",
        entidade="Wagner",
        tipo="Disponibilidade semanal",
        descricao="Professor crítico.",
        criticidade=90,
        sugestoes=[
            "Redistribuir aulas.",
            "Liberar horários.",
        ],
    )

    # Act
    arvore = ConstrutorArvoreCausa.construir(
        [
            evidencia,
        ]
    )

    # Assert
    assert arvore.possui_causas
    assert arvore.quantidade_raizes == 1

    raiz = arvore.raizes[0]

    assert raiz.titulo == "Wagner"
    assert raiz.criticidade == 90
    assert len(raiz.filhos) == 2


def test_filhos_sao_ordenados() -> None:
    """
    Verifica se os filhos também são
    ordenados por criticidade.
    """

    # Arrange
    pai = NoCausa(
        titulo="Professor",
        descricao="Professor analisado.",
        categoria="Professor",
        criticidade=90,
    )

    filho1 = NoCausa(
        titulo="B",
        descricao="Causa secundária.",
        categoria="Sugestão",
        criticidade=20,
    )

    filho2 = NoCausa(
        titulo="A",
        descricao="Causa principal.",
        categoria="Sugestão",
        criticidade=70,
    )

    pai.adicionar_filho(
        filho1,
    )

    pai.adicionar_filho(
        filho2,
    )

    arvore = ArvoreCausa()

    arvore.adicionar_raiz(
        pai,
    )

    # Act
    arvore.ordenar()

    # Assert
    assert pai.filhos[0].criticidade == 70
    assert pai.filhos[1].criticidade == 20
