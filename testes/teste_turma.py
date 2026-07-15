"""
Teste do modelo Turma.
"""

from modelos.turma import Turma


def executar():
    turma = Turma(
        id=1,
        nome="1º Ano A",
        ano=1,
        letra="A"
    )

    print(turma)
    print(turma.id)
    print(turma.ano)
    print(turma.letra)
    print(turma.carga_horaria)
    print(turma.ativa)


if __name__ == "__main__":
    executar()
    