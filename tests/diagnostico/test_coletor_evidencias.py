"""
Testes do coletor de evidências.
"""

from diagnostico.coletor_evidencias import (
    ColetorEvidencias,
)
from diagnostico.evidencia import Evidencia


def test_agrupar_por_entidade() -> None:
    """
    Verifica o agrupamento das evidências.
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

    grupos = ColetorEvidencias.agrupar_por_entidade(
        evidencias,
    )

    assert len(grupos) == 2

    assert "Wagner" in grupos
    assert "Ivan" in grupos

    assert len(grupos["Wagner"]) == 2

    assert len(grupos["Ivan"]) == 1
