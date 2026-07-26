"""
Mentiva Horários

Sistema de geração automática de horários escolares.
"""

from application.gerar_horario import gerar_escola
from database.schema import criar_schema

def exibir_grade(
    codigo_turma: str,
    grade: dict[str, dict[int, str]],
) -> None:
    """
    Exibe a grade semanal de uma turma no terminal.
    """
    dias = ["SEG", "TER", "QUA", "QUI", "SEX"]

    print()
    print(f"Horário gerado para a turma {codigo_turma}")
    print("-" * 76)

    cabecalho = "Aula".ljust(8)

    for dia in dias:
        cabecalho += dia.center(13)

    print(cabecalho)
    print("-" * 76)

    for aula in range(1, 8):
        linha = str(aula).ljust(8)

        for dia in dias:
            professor = grade[dia][aula]
            linha += professor[:12].center(13)

        print(linha)

    print("-" * 76)


def main() -> None:
    """
    Gera e exibe os horários de todas as turmas da escola.
    """
    criar_schema()

    try:
        grades = gerar_escola()

        for codigo_turma in sorted(grades):
            exibir_grade(
                codigo_turma,
                grades[codigo_turma],
            )

        print()
        print(
            f"{len(grades)} grades geradas com sucesso."
        )
        print(
            "Horários gerados sem choques entre professores."
        )

    except ValueError as erro:
        print()
        print(f"Erro ao gerar horários: {erro}")


if __name__ == "__main__":
    main()
