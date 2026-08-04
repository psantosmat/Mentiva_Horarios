"""
Testes do relacionador de professores.
"""

from diagnostico.evidencia import Evidencia
from diagnostico.grupo_entidade import GrupoEntidade
from diagnostico.relacionadores import (
    ProfessorRelacionador,
)


def test_relaciona_professor_as_turmas() -> None:
    """
    Verifica se as turmas dos metadados
    são adicionadas como relacionamentos.
    """

    grupo = GrupoEntidade(
        entidade="Wagner",
    )

    grupo.adicionar(
        Evidencia(
            categoria="Professor",
            entidade="Wagner",
            tipo="Disponibilidade semanal",
            descricao="Professor sem margem.",
            criticidade=90,
            metadados={
                "turmas": [
                    "2A",
                    "2B",
                    "2A",
                ],
            },
        )
    )

    grupos = ProfessorRelacionador.executar(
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
        "Disponibilidade semanal",
    }


def test_ignora_grupo_que_nao_e_professor() -> None:
    """
    Verifica se evidências de outras categorias
    não geram relacionamentos de professor.
    """

    grupo = GrupoEntidade(
        entidade="5A",
    )

    grupo.adicionar(
        Evidencia(
            categoria="Turma",
            entidade="5A",
            tipo="Carga semanal",
            descricao="Carga incompleta.",
            criticidade=80,
            metadados={
                "turmas": [
                    "2A",
                ],
            },
        )
    )

    ProfessorRelacionador.executar(
        [
            grupo,
        ]
    )

    assert grupo.relacionamentos == set()
    assert grupo.dependencias == set()
