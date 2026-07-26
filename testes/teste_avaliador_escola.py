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

    avaliadores = avaliador.avaliadores()

    resumo = avaliador.resumo()

    assert resumo["quantidade_turmas"] == 10
    assert resumo["quantidade_aulas"] == 350
    assert resumo["media_aulas_por_turma"] == 35.0
    assert resumo["aulas_isoladas"] == 31
    assert resumo["interrupcoes"] == 51
    assert resumo["trocas_professor"] == 162
    assert resumo["pontuacao"] == 244

    assert resumo["media_aulas_isoladas"] == 3.1
    assert resumo["media_interrupcoes"] == 5.1
    assert resumo["media_trocas_professor"] == 16.2

    assert len(avaliadores) == 10

    assert sorted(avaliadores.keys()) == avaliador.turmas

    for turma in avaliador.turmas:
        assert avaliadores[turma].grade == grades[turma]

    assert avaliadores[turma].lotacao == LOTACOES[turma]

    assert avaliador.quantidade_turmas() == len(LOTACOES)

    assert avaliador.turmas == sorted(LOTACOES.keys())

    assert avaliador.quantidade_aulas() == 350

    assert avaliador.media_aulas_por_turma() == 35.0

    assert avaliador.total_aulas_isoladas() >= 0

    assert avaliador.total_interrupcoes() >= 0

    assert avaliador.total_trocas_professor() >= 0

    assert avaliador.pontuacao_total() >= 0

    print()
    print("=" * 50)
    print("AVALIADOR GLOBAL DA ESCOLA")
    print("=" * 50)

    print(f"Quantidade de turmas: " f"{avaliador.quantidade_turmas()}")

    print("Turmas: " + ", ".join(avaliador.turmas))

    print(f"Quantidade total de aulas: " f"{avaliador.quantidade_aulas()}")

    print(f"Média de aulas por turma: " f"{avaliador.media_aulas_por_turma():.1f}")

    print(f"Avaliadores por turma: " f"{len(avaliadores)}")

    print(f"Total de aulas isoladas: " f"{avaliador.total_aulas_isoladas()}")

    print(f"Total de interrupções: " f"{avaliador.total_interrupcoes()}")

    print(f"Total de trocas de professor: " f"{avaliador.total_trocas_professor()}")

    print(f"Pontuação total da escola: " f"{avaliador.pontuacao_total()}")

    print("Resumo global:", resumo)

    print(
    f"Média de aulas isoladas por turma: "
    f"{avaliador.media_aulas_isoladas()}"
    )

    print(
        f"Média de interrupções por turma: "
        f"{avaliador.media_interrupcoes()}"
    )

    print(
        f"Média de trocas por turma: "
        f"{avaliador.media_trocas_professor()}"
    )

    print("=" * 50)


if __name__ == "__main__":
    executar()
