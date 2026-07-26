"""
Montagem do diagnóstico detalhado de uma grade.
"""


def montar_diagnostico(
    resumo: dict,
    ocorrencias: dict,
) -> dict:
    """
    Monta o diagnóstico completo da grade.
    """

    return {
        "resumo": dict(resumo),
        "ocorrencias": {
            "aulas_isoladas": list(
                ocorrencias.get(
                    "aulas_isoladas",
                    [],
                )
            ),
            "interrupcoes": list(
                ocorrencias.get(
                    "interrupcoes",
                    [],
                )
            ),
        },
    }
