"""
Testes do GrupoEntidade.
"""

from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import GrupoEntidade


def test_adiciona_evidencias() -> None:
    """
    Verifica o agrupamento das evidências.
    """

    grupo = GrupoEntidade(
        entidade="Wagner",
    )

    grupo.adicionar(
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Disponibilidade",
            descricao="Sem margem.",
            criticidade=90,
        )
    )

    grupo.adicionar(
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Carga",
            descricao="Carga elevada.",
            criticidade=70,
        )
    )

    assert grupo.quantidade == 2
    assert grupo.criticidade_maxima == 90
    assert grupo.criticidade_media == 80.0
    assert grupo.possui_evidencias


def test_categorias_e_tipos() -> None:
    """
    Verifica os conjuntos derivados.
    """

    grupo = GrupoEntidade(
        entidade="2A",
    )

    grupo.adicionar(
        Evidencia(
            categoria="Turma",
            entidade="2A",
            tipo="Carga",
            descricao="Carga incompleta.",
            criticidade=60,
        )
    )

    grupo.adicionar(
        Evidencia(
            categoria="Turma",
            entidade="2A",
            tipo="Professor",
            descricao="Professor crítico.",
            criticidade=90,
        )
    )

    assert grupo.categorias == {
        "Turma",
    }

    assert grupo.tipos == {
        "Carga",
        "Professor",
    }

