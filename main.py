"""
Mentiva Horários

Sistema de geração automática de horários escolares.
"""

from application.gerar_horario import gerar


def exibir_grade(
    codigo_turma: str,
    grade: dict[str, dict[int, str]],
) -> None:
    """
    Exibe a grade semanal no terminal.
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
    Executa uma geração de horário para teste.
    """
    codigo_turma = "2B"

    try:
        grade = gerar(codigo_turma)
        exibir_grade(codigo_turma, grade)

        print()
        print("Grade gerada e auditada com sucesso.")

    except ValueError as erro:
        print()
        print(f"Erro ao gerar horário: {erro}")


if __name__ == "__main__":
    main()
