"""
Controle de migrações do banco.
"""

from database.schema import criar_schema
from database.seed import executar_seed


def executar_migracoes() -> None:
    """
    Cria a estrutura e carrega os dados iniciais.
    """

    criar_schema()
    executar_seed()