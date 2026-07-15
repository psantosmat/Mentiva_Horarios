"""
Teste do modelo Lotação.
"""

from modelos.lotacao import Lotacao


def executar():
    lotacao = Lotacao(
        id=1,
        professor_id=1,
        turma_id=1,
        quantidade_aulas=20
    )

    print(lotacao)
    print(lotacao.id)
    print(lotacao.professor_id)
    print(lotacao.turma_id)
    print(lotacao.quantidade_aulas)


if __name__ == "__main__":
    executar()