"""
Teste do avaliador de qualidade da grade.
"""

from dados.lotacoes import LOTACOES

from solver.avaliador import AvaliadorHorario
from solver.escola import GeradorEscola


def executar() -> None:
    gerador = GeradorEscola(
        lotacoes=LOTACOES,
    )

    grades = gerador.resolver()

    grade = grades["2B"]

    avaliador = AvaliadorHorario(
        grade=grade,
        lotacao=LOTACOES["2B"],
    )

    resumo = avaliador.resumo()

    print()
    print("=" * 50)
    print("AVALIADOR DA GRADE")
    print("=" * 50)

    print(f"Aulas isoladas : " f"{resumo['aulas_isoladas']}")

    print(f"Interrupções    : " f"{resumo['interrupcoes']}")

    print(f"Trocas          : " f"{resumo['trocas_professor']}")

    print(f"Pontuação       : " f"{resumo['pontuacao']}")

    print()
    print("=" * 50)
    print("AULAS ISOLADAS")
    print("=" * 50)

    for ocorrencia in avaliador.ocorrencias["aulas_isoladas"]:
        print(f"{ocorrencia['dia']} " f"- Aula {ocorrencia['horario']}")

        for aula, professor in ocorrencia["sequencia"].items():
            print(f"   {aula}ª -> {professor}")

        print()

    print("=" * 50)
    print("INTERRUPÇÕES")
    print("=" * 50)

    for ocorrencia in avaliador.ocorrencias["interrupcoes"]:
        print(f"{ocorrencia['dia']} " f"- {ocorrencia['professor']}")

        print(
            "   Horários interrompidos: "
            + ", ".join(f"{aula}ª" for aula in ocorrencia["horarios_interrompidos"])
        )

        for aula, professor in ocorrencia["sequencia"].items():
            print(f"   {aula}ª -> {professor}")

        print()


if __name__ == "__main__":
    executar()
