"""
Gerenciamento da conexão com o banco SQLite.
"""

import sqlite3
from pathlib import Path


PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_DADOS = PASTA_PROJETO / "dados"
CAMINHO_BANCO = PASTA_DADOS / "mentiva.db"


class ConexaoBanco:
    """
    Responsável por fornecer conexões SQLite.
    """

    @staticmethod
    def obter_conexao(
        caminho_banco: Path | None = None,
    ) -> sqlite3.Connection:

        banco = caminho_banco or CAMINHO_BANCO

        banco.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        conexao = sqlite3.connect(banco)

        conexao.row_factory = sqlite3.Row

        conexao.execute(
            "PRAGMA foreign_keys = ON"
        )

        return conexao