"""
Executa a migração de turmas e lotações.
"""

from .criar_tabela_lotacoes import (
    executar as criar_tabela_lotacoes,
)
from .importar_lotacoes import (
    executar as importar_lotacoes,
)
from .importar_turmas import (
    executar as importar_turmas,
)


def executar() -> None:
    """
    Executa todas as etapas da migração.
    """

    print("Iniciando migração de turmas " "e lotações...")

    criar_tabela_lotacoes()
    importar_turmas()
    importar_lotacoes()

    print("Migração concluída com sucesso.")


if __name__ == "__main__":
    executar()

