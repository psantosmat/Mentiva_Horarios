"""
Criação da estrutura do banco de dados.
"""

from database.conexao import ConexaoBanco


def criar_schema() -> None:
    """
    Cria todas as tabelas do sistema.
    """

    conexao = ConexaoBanco.obter_conexao()

    try:
        cursor = conexao.cursor()

        # ==========================================================
        # COMPONENTES
        # ==========================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS componentes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL UNIQUE,
                nome TEXT NOT NULL UNIQUE,
                cor TEXT,
                ordem INTEGER NOT NULL,
                ativo INTEGER NOT NULL DEFAULT 1
            );
        """)

        # ==========================================================
        # PROFESSORES
        # ==========================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS professores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                matricula TEXT UNIQUE,
                carga_horaria INTEGER NOT NULL,
                max_aulas_dia INTEGER NOT NULL DEFAULT 6,
                ativo INTEGER NOT NULL DEFAULT 1,
                observacoes TEXT
            );
        """)

        conexao.commit()

    finally:
        conexao.close()


        # ==========================================================
        # TURMAS
        # ==========================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS turmas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL UNIQUE,
                nome TEXT NOT NULL,
                professor_base TEXT,
                situacao TEXT NOT NULL DEFAULT 'Ativa',
                observacoes TEXT
            );
        """)