"""
Teste do modelo Restrição.
"""

from modelos.restricao import Restricao


def executar():
    restricao = Restricao(
        id=1,
        professor_id=3,
        dia_semana="SEGUNDA",
        aula_inicial=1,
        aula_final=4,
        disponivel=False
    )

    print(restricao)
    print(restricao.id)
    print(restricao.professor_id)
    print(restricao.dia_semana)
    print(restricao.aula_inicial)
    print(restricao.aula_final)
    print(restricao.disponivel)


if __name__ == "__main__":
    executar()