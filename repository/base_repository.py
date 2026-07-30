"""
Repositório base do sistema.
"""

import sqlite3
from typing import Generic
from typing import TypeVar

from database.conexao import ConexaoBanco

T = TypeVar("T")


class BaseRepository(Generic[T]):
    """
    Classe base para todos os repositórios.
    """

    def __init__(self) -> None:
        """
        Abre uma conexão com o banco e cria o cursor.
        """

        self._conexao = ConexaoBanco.obter_conexao()
        self._cursor = self._conexao.cursor()

    def executar(
        self,
        sql: str,
        parametros: tuple = (),
    ) -> sqlite3.Cursor:
        """
        Executa comandos INSERT, UPDATE e DELETE.

        Retorna o cursor para permitir acesso ao último ID
        inserido e à quantidade de registros afetados.
        """

        try:
            self._cursor.execute(sql, parametros)
            self._conexao.commit()

            return self._cursor

        except Exception:
            self._conexao.rollback()
            raise

    def buscar_um(
        self,
        sql: str,
        parametros: tuple = (),
    ) -> sqlite3.Row | None:
        """
        Executa uma consulta e retorna um único registro.
        """

        self._cursor.execute(sql, parametros)

        return self._cursor.fetchone()

    def buscar_todos(
        self,
        sql: str,
        parametros: tuple = (),
    ) -> list[sqlite3.Row]:
        """
        Executa uma consulta e retorna todos os registros.
        """

        self._cursor.execute(sql, parametros)

        return self._cursor.fetchall()

    @property
    def ultimo_id(self) -> int | None:
        """
        Retorna o ID do último registro inserido.
        """

        return self._cursor.lastrowid

    def fechar(self) -> None:
        """
        Fecha o cursor e a conexão com o banco.
        """

        self._cursor.close()
        self._conexao.close()

    def __enter__(self):
        """
        Permite utilizar o repositório com o comando with.
        """

        return self

    def __exit__(
        self,
        tipo_erro,
        valor_erro,
        rastreamento,
    ) -> None:
        """
        Fecha automaticamente a conexão ao sair do bloco with.
        """

        self.fechar()
