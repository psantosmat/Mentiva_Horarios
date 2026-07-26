from auditoria.contexto import ContextoAuditoria
from auditoria.grade_atual import GradeAtual
from auditoria.conflitos.analisador import (
    AnalisadorConflitos,
)
from auditoria.conflitos.modelos import (
    MotivoBloqueio,
)
from auditoria.conflitos.regras import (
    RegraMaximoDiario,
)

LOTACOES = {
    "2A": {
        "João": 4,
    },
    "3A": {
        "João": 2,
    },
}

GRADES = {
    "2A": {
        "SEG": {
            1: "João",
            2: "João",
            3: "João",
        },
    },
    "3A": {},
}

contexto = ContextoAuditoria.criar(
    lotacoes=LOTACOES,
    limites_diarios={
        "João": 3,
    },
    grade_atual=GradeAtual(GRADES),
)

analisador = AnalisadorConflitos(contexto)

analisador.regras = (RegraMaximoDiario(contexto),)

matriz = analisador.analisar(
    professor="João",
    turma="3A",
)

seg_4 = next(
    resultado
    for resultado in matriz.posicoes
    if resultado.dia == "SEG" and resultado.aula == 4
)

ter_1 = next(
    resultado
    for resultado in matriz.posicoes
    if resultado.dia == "TER" and resultado.aula == 1
)

assert not seg_4.utilizavel
assert MotivoBloqueio.MAXIMO_DIARIO in seg_4.motivos

assert ter_1.utilizavel
assert ter_1.motivos == []

print("RegraMaximoDiario validada com sucesso.")
