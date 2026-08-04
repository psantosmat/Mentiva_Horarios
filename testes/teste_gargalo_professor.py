from auditoria.contexto import ContextoAuditoria
from services.lotacao_service import LotacaoService
from solver.diagnostico import (
    AnalisadorGargaloProfessor,
)

lotacoes = LotacaoService().obter_lotacoes_para_geracao()

contexto = ContextoAuditoria.criar(
    lotacoes=lotacoes,
)

diagnostico = AnalisadorGargaloProfessor.analisar(
    contexto,
)

print(
    "Gargalos encontrados:",
    diagnostico.quantidade,
)

for gargalo in diagnostico.gargalos:
    print()
    print(
        gargalo.criticidade,
        gargalo.titulo,
    )
    print(
        gargalo.descricao,
    )

    for sugestao in gargalo.sugestoes:
        print(
            "-",
            sugestao,
        )
