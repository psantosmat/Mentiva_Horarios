"""
Cria a tabela de lotações.
"""

from database.conexao import ConexaoBanco


def executar() -> None:

    conexao = ConexaoBanco.obter_conexao()

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lotacoes (

            turma TEXT NOT NULL,

            professor TEXT NOT NULL,

            quantidade INTEGER NOT NULL,

            PRIMARY KEY (
                turma,
                professor
            )
        )
        """)

    conexao.commit()

    conexao.close()

    print("Tabela lotacoes criada com sucesso.")


if __name__ == "__main__":
    executar()
