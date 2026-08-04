"""
Testes do identificador
da causa raiz.
"""

from diagnostico.causa_raiz import (
    IdentificadorCausaRaiz,
)
from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import GrupoEntidade


def criar_grupo(
    entidade: str,
    criticidade: int,
) -> GrupoEntidade:

    grupo = GrupoEntidade(
        entidade=entidade,
    )

    grupo.adicionar(
        Evidencia(
            categoria="Professor",
            entidade=entidade,
            tipo="Teste",
            descricao="Teste.",
            criticidade=criticidade,
        )
    )

    return grupo


def test_identifica_maior_criticidade() -> None:
    """
    Deve retornar o grupo
    de maior criticidade.
    """

    grupos = [
        criar_grupo(
            "Ivan",
            60,
        ),
        criar_grupo(
            "Wagner",
            90,
        ),
        criar_grupo(
            "Ana Paula",
            70,
        ),
    ]

    resultado = IdentificadorCausaRaiz.identificar(
        grupos,
    )

    assert resultado is not None

    assert resultado.entidade == "Wagner"


def test_retorna_none_sem_grupos() -> None:
    """
    Não deve lançar exceção
    quando não existirem grupos.
    """

    assert (
        IdentificadorCausaRaiz.identificar(
            [],
        )
        is None
    )
