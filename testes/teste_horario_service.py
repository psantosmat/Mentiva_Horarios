"""
Teste do HorarioService.
"""

from application.gerar_horario import gerar


def executar() -> None:
    grade = gerar("2B")

    print("\n2º ANO B")
    print("-" * 75)

    dias = ("SEG", "TER", "QUA", "QUI", "SEX")

    for aula in range(1, 8):
        professores = [
            grade[dia][aula]
            for dia in dias
        ]

        print(
            f"{aula}ª | "
            + " | ".join(
                f"{professor:<12}"
                for professor in professores
            )
        )


if __name__ == "__main__":
    executar()