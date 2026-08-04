"""
Testes do agrupador de entidades.
"""

from diagnostico.agrupador_entidades import (
    AgrupadorEntidades,
)
from diagnostico.evidencia import Evidencia


def test_agrupar_entidades() -> None:
    """
    Verifica o agrupamento das entidades.
    """

    evidencias = [
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Disponibilidade",
            descricao="Sem margem.",
            criticidade=90,
        ),
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Carga",
            descricao="Carga elevada.",
            criticidade=70,
        ),
        Evidencia(
            categoria="Professor",
            entidade="Ivan",
            tipo="Disponibilidade",
            descricao="Margem pequena.",
            criticidade=60,
        ),
    ]

    grupos = AgrupadorEntidades.agrupar(
        evidencias,
    )

    assert len(grupos) == 2

    assert grupos[0].entidade == "Ivan"
    assert grupos[1].entidade == "Wagner"

    assert grupos[0].quantidade == 1
    assert grupos[1].quantidade == 2

    assert grupos[1].criticidade_maxima == 90
