"""
Testes do ResultadoExplicacao.
"""

from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import GrupoEntidade
from diagnostico.resultado_explicacao import (
    ResultadoExplicacao,
)


def test_resultado_vazio() -> None:
    """
    Verifica o estado inicial.
    """

    resultado = ResultadoExplicacao()

    assert resultado.total_evidencias == 0
    assert resultado.total_grupos == 0
    assert not resultado.possui_causa_raiz
    assert resultado.criticidade_maxima == 0


def test_resultado_com_causa_raiz() -> None:
    """
    Verifica as propriedades derivadas.
    """

    grupo = GrupoEntidade(
        entidade="Wagner",
    )

    grupo.adicionar(
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Disponibilidade",
            descricao="Professor crítico.",
            criticidade=90,
        )
    )

    resultado = ResultadoExplicacao(
        evidencias=grupo.evidencias,
        grupos=[
            grupo,
        ],
        causa_raiz=grupo,
    )

    assert resultado.total_evidencias == 1
    assert resultado.total_grupos == 1
    assert resultado.possui_causa_raiz
    assert resultado.criticidade_maxima == 90
