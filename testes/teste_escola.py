"""
Teste do gerador simultâneo de turmas.
"""

from dados.lotacoes import LOTACOES
from solver.escola import GeradorEscola


def executar() -> None:
    lotacoes = {
        "2B": LOTACOES["2B"],
        "3A": LOTACOES["3A"],
    }

    gerador = GeradorEscola(lotacoes)
    grades = gerador.resolver()

    for turma, grade in grades.items():
        print(f"\nTURMA {turma}")
        print("-" * 75)

        for aula in range(1, 8):
            professores = [
                grade[dia][aula]
                for dia in gerador.DIAS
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