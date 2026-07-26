from auditoria.contexto import ContextoAuditoria
from auditoria.grade_atual import GradeAtual
from auditoria.conflitos.analisador import AnalisadorConflitos
from auditoria.conflitos.modelos import MotivoBloqueio
from auditoria.conflitos.regras import RegraChoque

LOTACOES = {
    "2A": {
        "Wagner": 20,
    },
    "3A": {
        "Wagner": 2,
    },
}

GRADES = {
    "2A": {
        "SEG": {
            2: "Wagner",
        },
    },
    "3A": {},
}

contexto = ContextoAuditoria.criar(
    lotacoes=LOTACOES,
    grade_atual=GradeAtual(GRADES),
)

analisador = AnalisadorConflitos(contexto)

analisador.regras = (RegraChoque(contexto),)

matriz = analisador.analisar(
    professor="Wagner",
    turma="3A",
)

resultado = next(r for r in matriz.posicoes if r.dia == "SEG" and r.aula == 2)

assert not resultado.utilizavel
assert MotivoBloqueio.CHOQUE_DE_TURMAS in resultado.motivos

print("RegraChoque validada com sucesso.")
