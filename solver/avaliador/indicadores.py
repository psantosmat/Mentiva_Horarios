"""
Cálculo dos indicadores de qualidade de uma grade.
"""


def contar_aulas_isoladas(
    grade: dict,
) -> tuple[int, list[dict]]:
    """
    Conta aulas isoladas dentro da grade de uma turma.

    Uma aula é considerada isolada quando o professor
    anterior e o professor posterior são iguais, mas a
    aula atual pertence a outro professor.
    """

    total = 0
    ocorrencias = []

    for dia, horarios_dia in grade.items():

        aulas = sorted(horarios_dia)

        for indice in range(1, len(aulas) - 1):

            aula_anterior = aulas[indice - 1]
            aula_atual = aulas[indice]
            aula_posterior = aulas[indice + 1]

            professor_anterior = horarios_dia[aula_anterior]
            professor_atual = horarios_dia[aula_atual]
            professor_posterior = horarios_dia[aula_posterior]

            if (
                professor_anterior == professor_posterior
                and professor_atual != professor_anterior
            ):
                total += 1

                ocorrencias.append(
                    {
                        "dia": dia,
                        "horario": aula_atual,
                        "professor": professor_atual,
                        "entre_professor": professor_anterior,
                        "sequencia": {
                            aula_anterior: professor_anterior,
                            aula_atual: professor_atual,
                            aula_posterior: professor_posterior,
                        },
                    }
                )

    return total, ocorrencias


def contar_interrupcoes(
    grade: dict,
) -> tuple[int, list[dict]]:
    """
    Conta períodos de interrupção na sequência de aulas
    de um professor dentro da grade de uma turma.
    """

    total = 0
    ocorrencias = []

    for dia, horarios_dia in grade.items():

        professores = set(horarios_dia.values())

        for professor in professores:

            aulas_professor = sorted(
                aula for aula, nome in horarios_dia.items() if nome == professor
            )

            if len(aulas_professor) < 2:
                continue

            primeira_aula = aulas_professor[0]
            ultima_aula = aulas_professor[-1]

            horarios_interrompidos = [
                aula
                for aula in range(
                    primeira_aula + 1,
                    ultima_aula,
                )
                if horarios_dia.get(aula) != professor
            ]

            if not horarios_interrompidos:
                continue

            total += len(horarios_interrompidos)

            sequencia = {
                aula: horarios_dia[aula]
                for aula in range(
                    primeira_aula,
                    ultima_aula + 1,
                )
            }

            ocorrencias.append(
                {
                    "dia": dia,
                    "professor": professor,
                    "primeira_aula": primeira_aula,
                    "ultima_aula": ultima_aula,
                    "horarios_interrompidos": horarios_interrompidos,
                    "sequencia": sequencia,
                }
            )

    return total, ocorrencias


def contar_trocas_professor(
    grade: dict,
) -> int:
    """
    Conta as trocas de professor entre aulas consecutivas.
    """

    total = 0

    for horarios_dia in grade.values():

        aulas = sorted(horarios_dia)

        for indice in range(1, len(aulas)):

            professor_anterior = horarios_dia[aulas[indice - 1]]

            professor_atual = horarios_dia[aulas[indice]]

            if professor_atual != professor_anterior:
                total += 1

    return total
