from auditoria.contexto import ContextoAuditoria
from auditoria.grade_atual import GradeAtual
from auditoria.conflitos.analisador import AnalisadorConflitos
from auditoria.conflitos.modelos import MotivoBloqueio
from auditoria.conflitos.regras import RegraProfessorBase

LOTACOES = {
    "2A": {
        "Wagner": 20,
        "João": 2,
    },
}

GRADES = {
    "2A": {
        "SEG": {
            1: "Wagner",
            2: "João",
        },
    },
}

contexto = ContextoAuditoria.criar(
    lotacoes=LOTACOES,
    professores_base={
        "2A": "Wagner",
    },
    grade_atual=GradeAtual(GRADES),
)

analisador = AnalisadorConflitos(contexto)

analisador.regras = (RegraProfessorBase(contexto),)

matriz = analisador.analisar(
    professor="João",
    turma="2A",
)

seg_1 = next(
    resultado
    for resultado in matriz.posicoes
    if resultado.dia == "SEG" and resultado.aula == 1
)

seg_2 = next(
    resultado
    for resultado in matriz.posicoes
    if resultado.dia == "SEG" and resultado.aula == 2
)

assert not seg_1.utilizavel
assert MotivoBloqueio.PROFESSOR_BASE in seg_1.motivos

assert seg_2.utilizavel
assert seg_2.motivos == []

print("RegraProfessorBase validada com sucesso.")
