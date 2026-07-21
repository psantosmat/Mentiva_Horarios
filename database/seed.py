"""
Carga inicial do banco de dados.
"""

from database.conexao import ConexaoBanco


def executar_seed() -> None:
    """
    Insere os registros iniciais.
    """

    conexao = ConexaoBanco.obter_conexao()

    try:
        cursor = conexao.cursor()

        componentes = [
            (
                "BASE",
                "Base",
                "#1976D2",
                1,
            ),
            (
                "NAO_BASE",
                "Não-base",
                "#388E3C",
                2,
            ),
        ]

        cursor.executemany(
            """
            INSERT OR IGNORE INTO componentes
            (
                codigo,
                nome,
                cor,
                ordem
            )
            VALUES
            (
                ?, ?, ?, ?
            )
            """,
            componentes,
        )

        conexao.commit()

    finally:
        conexao.close()