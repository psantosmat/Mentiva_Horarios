"""
Teste inicial do gerador de horários.
"""

from solver.gerador import GeradorHorario
from dados.lotacoes import LOTACOES

gerador = GeradorHorario(
    LOTACOES["2B"]
)

def executar() -> None:
    lotacao_2b = {
        "Wagner": 21,
        "Helena": 2,
        "Alessandra": 2,
        "Judokan": 2,
        "Ademildo": 2,
        "Ivan": 1,
        "Dulcina": 1,
        "Mariana": 1,
        "Luana": 1,
        "Emilene": 1,
        "Ana Paula": 1,
    }

    gerador = GeradorHorario(lotacao_2b)
    grade = gerador.resolver()

    print("\n2º ANO B")
    print("-" * 70)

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

        quantidade_ademildo = sum(
            1
            for dia in gerador.DIAS
            for aula in gerador.AULAS
            if grade[dia][aula] == "Ademildo"
        )

        print("\nAulas do Ademildo:", quantidade_ademildo)


if __name__ == "__main__":
    executar()