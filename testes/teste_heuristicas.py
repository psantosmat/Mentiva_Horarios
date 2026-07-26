from auditoria.conflitos.modelos import (
    MotivoBloqueio,
)

from auditoria.sugestoes import (
    CategoriaSugestao,
    HeuristicasSugestoes,
)

motivos_testados = [
    MotivoBloqueio.PROFESSOR_BASE,
    MotivoBloqueio.CHOQUE_DE_TURMAS,
    MotivoBloqueio.PROFESSOR_OCUPADO,
    MotivoBloqueio.MAXIMO_DIARIO,
    MotivoBloqueio.FORA_DA_DISPONIBILIDADE,
    MotivoBloqueio.FORA_DO_PERIODO,
]


for motivo in motivos_testados:
    sugestoes = HeuristicasSugestoes.gerar(motivo)

    assert len(sugestoes) >= 1

    print(
        motivo.name,
        "->",
        sugestoes[0].descricao,
    )


sugestoes_livre = HeuristicasSugestoes.gerar(MotivoBloqueio.LIVRE)

assert sugestoes_livre == []


sugestoes_outra_restricao = HeuristicasSugestoes.gerar(MotivoBloqueio.OUTRA_RESTRICAO)

assert len(sugestoes_outra_restricao) == 1

assert sugestoes_outra_restricao[0].categoria == CategoriaSugestao.GERAL


print("\nHeurísticas validadas.")
