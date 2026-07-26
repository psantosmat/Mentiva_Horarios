from auditoria.sugestoes import (
    CategoriaSugestao,
    Sugestao,
)

sugestao = Sugestao(
    descricao="Mover uma aula para sexta-feira.",
    categoria=CategoriaSugestao.CHOQUE,
    prioridade=1,
    impacto=2.5,
)

assert sugestao.descricao.startswith("Mover")

assert sugestao.categoria == CategoriaSugestao.CHOQUE

assert sugestao.prioridade == 1

assert sugestao.impacto == 2.5

print("Modelos de sugestões validados.")
