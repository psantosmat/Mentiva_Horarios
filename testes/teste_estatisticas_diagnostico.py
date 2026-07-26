"""
Teste das estatísticas consolidadas do diagnóstico.
"""

from auditoria.conflitos.modelos import (
    DiagnosticoConflito,
    MatrizProfessorTurma,
    MotivoBloqueio,
    PosicaoHorario,
    ResultadoPosicao,
)
from auditoria.diagnostico import (
    EstatisticasDiagnostico,
)

matriz = MatrizProfessorTurma(
    professor="João",
    turma="3A",
    posicoes=[
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=1,
            ),
            utilizavel=True,
        ),
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=2,
            ),
            utilizavel=True,
        ),
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=3,
            ),
            utilizavel=False,
            motivos=[
                MotivoBloqueio.FORA_DA_DISPONIBILIDADE,
            ],
        ),
        ResultadoPosicao(
            posicao=PosicaoHorario(
                turma="3A",
                dia="SEG",
                aula=4,
            ),
            utilizavel=False,
            motivos=[
                MotivoBloqueio.PROFESSOR_BASE,
            ],
        ),
    ],
)

diagnostico = DiagnosticoConflito(
    professor="João",
    turma="3A",
    carga_necessaria=20,
    carga_alocada=8,
    posicoes_utilizaveis=18,
    matriz=matriz,
    bloqueios={
        MotivoBloqueio.FORA_DA_DISPONIBILIDADE: 1,
        MotivoBloqueio.PROFESSOR_BASE: 1,
    },
)

estatisticas = EstatisticasDiagnostico(diagnostico)

assert estatisticas.total_livres == 18
assert estatisticas.total_bloqueadas == 2
assert estatisticas.total_posicoes == 20

assert (
    round(
        estatisticas.percentual_livre,
        1,
    )
    == 90.0
)

assert (
    round(
        estatisticas.percentual_bloqueado,
        1,
    )
    == 10.0
)

assert (
    round(
        estatisticas.percentual_carga_alocada,
        1,
    )
    == 40.0
)

assert (
    round(
        estatisticas.percentual_carga_restante,
        1,
    )
    == 60.0
)

assert estatisticas.viabilidade

ordenados = estatisticas.bloqueios_ordenados()

assert len(ordenados) == 2

assert ordenados[0][1] == 1
assert ordenados[1][1] == 1

assert (
    round(
        estatisticas.percentual_bloqueio(MotivoBloqueio.FORA_DA_DISPONIBILIDADE),
        1,
    )
    == 50.0
)

assert (
    round(
        estatisticas.indice_viabilidade,
        1,
    )
    == 150.0
)

assert estatisticas.classificacao_viabilidade == "Excelente"

assert estatisticas.possui_viabilidade

assert estatisticas.sobra == 6
assert estatisticas.deficit == 0

print("EstatisticasDiagnostico validada com sucesso.")
