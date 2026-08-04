from solver.diagnostico import (
    DiagnosticoSolver,
    Gargalo,
)

diagnostico = DiagnosticoSolver()

diagnostico.adicionar(
    Gargalo(
        tipo="Professor",
        titulo="Wagner",
        descricao="Disponibilidade insuficiente.",
        criticidade=95,
        sugestoes=[
            "Aumentar disponibilidade",
            "Reduzir carga",
        ],
    )
)

diagnostico.adicionar(
    Gargalo(
        tipo="Turma",
        titulo="5B",
        descricao="Carga incompleta.",
        criticidade=80,
    )
)

diagnostico.ordenar()

print(diagnostico.quantidade)

for gargalo in diagnostico.gargalos:
    print(
        gargalo.criticidade,
        gargalo.titulo,
    )
