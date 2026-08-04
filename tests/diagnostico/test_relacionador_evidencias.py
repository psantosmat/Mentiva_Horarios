"""
Testes do orquestrador
dos relacionadores.
"""

from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import GrupoEntidade
from diagnostico.relacionador_evidencias import (
    RelacionadorEvidencias,
)


def test_orquestrador_executa_relacionadores() -> None:
    """
    Verifica se o orquestrador executa
    os relacionadores registrados.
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
            metadados={
                "turmas": [
                    "2A",
                    "2B",
                ],
            },
        )
    )

    grupos = RelacionadorEvidencias.executar(
        [
            grupo,
        ]
    )

    resultado = grupos[0]

    assert resultado.relacionamentos == {
        "2A",
        "2B",
    }

    assert resultado.dependencias == {
        "Disponibilidade",
    }
