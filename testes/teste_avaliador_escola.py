"""
Teste inicial do avaliador global da escola.
"""

from dados.lotacoes import LOTACOES
from solver.avaliador import AvaliadorEscola
from solver.escola import GeradorEscola

def executar() -> None:
    """
    Gera as grades e valida a estrutura inicial
    do avaliador global da escola.
    """

    gerador = GeradorEscola(
        lotacoes=LOTACOES,
    )

    grades = gerador.resolver()

    avaliador = AvaliadorEscola(
        grades=grades,
        lotacoes=LOTACOES,
    )

    assert avaliador.quantidade_turmas() == len(LOTACOES)

    assert avaliador.turmas == sorted(LOTACOES.keys())

    print()
    print("=" * 50)
    print("AVALIADOR GLOBAL DA ESCOLA")
    print("=" * 50)
    print(f"Quantidade de turmas: " f"{avaliador.quantidade_turmas()}")
    print("Turmas: " + ", ".join(avaliador.turmas))
    print("=" * 50)


if __name__ == "__main__":
    executar()
