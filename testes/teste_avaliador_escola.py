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

    assert avaliador.quantidade_aulas() == 350
    
    assert avaliador.media_aulas_por_turma() == 35.0

    print()
    print("=" * 50)
    print("AVALIADOR GLOBAL DA ESCOLA")
    print("=" * 50)
    print(f"Quantidade de turmas: " f"{avaliador.quantidade_turmas()}")
    print("Turmas: " + ", ".join(avaliador.turmas))
    print(
        f"Quantidade total de aulas: "
        f"{avaliador.quantidade_aulas()}"
    )

    print(
        f"Média de aulas por turma: "
        f"{avaliador.media_aulas_por_turma():.1f}"
    )
    
    print("=" * 50)


if __name__ == "__main__":
    executar()
