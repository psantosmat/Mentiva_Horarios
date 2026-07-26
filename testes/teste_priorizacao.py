from auditoria.sugestoes import (
    CategoriaSugestao,
    PriorizadorSugestoes,
    Sugestao,
)

sugestoes = [
    Sugestao(
        "Sugestão C",
        CategoriaSugestao.GERAL,
        prioridade=3,
        impacto=2,
    ),
    Sugestao(
        "Sugestão A",
        CategoriaSugestao.GERAL,
        prioridade=1,
        impacto=3,
    ),
    Sugestao(
        "Sugestão B",
        CategoriaSugestao.GERAL,
        prioridade=1,
        impacto=5,
    ),
    Sugestao(
        "Sugestão D",
        CategoriaSugestao.GERAL,
        prioridade=2,
        impacto=1,
    ),
]


ordenadas = PriorizadorSugestoes.ordenar(sugestoes)


for sugestao in ordenadas:

    print(
        sugestao.prioridade,
        sugestao.impacto,
        sugestao.descricao,
    )


assert ordenadas[0].descricao == "Sugestão B"

assert ordenadas[1].descricao == "Sugestão A"

assert ordenadas[2].descricao == "Sugestão D"

assert ordenadas[3].descricao == "Sugestão C"

print("\nPriorização validada.")
