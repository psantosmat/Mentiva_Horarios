"""
Camada de banco de dados do Mentiva Horários.
"""

from .conexao import (
    CAMINHO_BANCO,
    ConexaoBanco,
)

__all__ = [
    "CAMINHO_BANCO",
    "ConexaoBanco",
]