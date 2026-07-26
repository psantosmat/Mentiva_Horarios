"""
Teste do RankingProfessores.
"""

from auditoria.contexto import ContextoAuditoria
from auditoria.diagnostico import RankingProfessores
from auditoria.grade_atual import GradeAtual

LOTACOES = {
    "2A": {
        "João": 3,
    },
    "3A": {
        "Maria": 2,
    },
}

GRADES = {
    "2A": {},
    "3A": {},
}

contexto = ContextoAuditoria.criar(
    lotacoes=LOTACOES,
    grade_atual=GradeAtual(GRADES),
)

ranking = RankingProfessores(contexto).gerar()

assert len(ranking) == 2

assert ranking[0].indice_viabilidade <= (ranking[1].indice_viabilidade)

for item in ranking:

    assert item.professor != ""

    assert item.turma != ""

    assert item.carga_necessaria >= 0

    assert item.carga_alocada >= 0

    assert item.carga_restante >= 0

    assert item.posicoes_livres >= 0

    assert item.posicoes_bloqueadas >= 0

    assert item.classificacao in (
        "Excelente",
        "Boa",
        "Atenção",
        "Crítica",
    )

print("RankingProfessores validado com sucesso.")
