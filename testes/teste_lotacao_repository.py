"""
Teste do LotacaoRepository.
"""

from repository.lotacao_repository import (
    LotacaoRepository
)


def executar():

    lotacoes = LotacaoRepository.listar_por_turma(
        "2B"
    )

    print()

    for lotacao in lotacoes:
        print(
            f"{lotacao.professor:<15}"
            f"{lotacao.quantidade}"
        )

    print()
    print(
        LotacaoRepository.lotacao_solver("2B")
    )


if __name__ == "__main__":
    executar()