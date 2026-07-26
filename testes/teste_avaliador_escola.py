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

    ranking = avaliador.ranking_turmas()

    melhor = avaliador.melhor_turma()
    pior = avaliador.pior_turma()

    diagnostico = avaliador.diagnostico()

    mensagem = avaliador.mensagem_diagnostico()

    assert diagnostico["mensagem"] == mensagem

    assert mensagem == (
    "O principal ponto de atenção "
    "do horário são as trocas de professor."
)

    assert diagnostico["melhor_turma"] == melhor
    assert diagnostico["pior_turma"] == pior
    assert diagnostico["aulas_isoladas"] == 31
    assert diagnostico["interrupcoes"] == 51
    assert diagnostico["trocas_professor"] == 162
    assert diagnostico["pontuacao"] == 244

    assert melhor == ranking[0]
    assert pior == ranking[-1]

    assert melhor is not None
    assert pior is not None

    assert len(ranking) == 10

    assert sorted(
        turma for turma, _ in ranking
    ) == avaliador.turmas

    assert ranking == sorted(
        ranking,
        key=lambda item: (
            item[1],
            item[0],
        ),
    )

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

    print("Ranking das turmas:")

    for posicao, (
        turma,
        pontuacao,
    ) in enumerate(
        ranking,
        start=1,
    ):
        print(f"{posicao:>2}º " f"{turma:<2} -> " f"{pontuacao} pontos")

    print()

    print(
        f"Melhor turma: "
        f"{melhor[0]} "
        f"({melhor[1]} pontos)"
    )

    print(
        f"Pior turma: "
        f"{pior[0]} "
        f"({pior[1]} pontos)"
    )

    print()

    print("Diagnóstico global:")
    print(diagnostico)

    print()
    print("Mensagem do diagnóstico:")
    print(mensagem)

    print("=" * 50)


if __name__ == "__main__":
    executar()
