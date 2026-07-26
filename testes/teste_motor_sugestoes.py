from auditoria.conflitos.modelos import (
    DiagnosticoConflito,
    MatrizProfessorTurma,
    MotivoBloqueio,
)

from auditoria.sugestoes import (
    MotorSugestoes,
)

diagnostico = DiagnosticoConflito(
    professor="Ivan",
    turma="2A",
    carga_necessaria=2,
    carga_alocada=0,
    posicoes_utilizaveis=8,
    matriz=MatrizProfessorTurma(
        professor="Ivan",
        turma="2A",
    ),
    bloqueios={
        MotivoBloqueio.PROFESSOR_BASE: 4,
        MotivoBloqueio.MAXIMO_DIARIO: 2,
        MotivoBloqueio.CHOQUE_DE_TURMAS: 1,
    },
)


sugestoes = MotorSugestoes.gerar(diagnostico)


assert len(sugestoes) == 3


for sugestao in sugestoes:

    print(
        sugestao.categoria.value,
        "->",
        sugestao.descricao,
    )


print("\nMotor de sugestões validado.")
