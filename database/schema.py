"""
Criação e atualização da estrutura do banco de dados.
"""

from sqlite3 import Connection

from database.conexao import ConexaoBanco


def _obter_colunas(
    conexao: Connection,
    tabela: str,
) -> set[str]:
    """
    Retorna os nomes das colunas existentes em uma tabela.
    """

    cursor = conexao.execute(f"PRAGMA table_info({tabela})")

    return {registro["name"] for registro in cursor.fetchall()}


def _adicionar_coluna_se_ausente(
    conexao: Connection,
    tabela: str,
    coluna: str,
    definicao: str,
) -> bool:
    """
    Adiciona uma coluna quando ela ainda não existe.

    Retorna True quando a coluna foi adicionada.
    """

    colunas = _obter_colunas(
        conexao,
        tabela,
    )

    if coluna in colunas:
        return False

    conexao.execute(f"""
        ALTER TABLE {tabela}
        ADD COLUMN {coluna} {definicao}
        """)

    return True


def criar_schema() -> None:
    """
    Cria e atualiza todas as tabelas do sistema.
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
                nome_horario TEXT NOT NULL,
                matricula TEXT UNIQUE,
                carga_horaria INTEGER NOT NULL,
                tipo TEXT NOT NULL
                    DEFAULT 'Professor base',
                situacao TEXT NOT NULL
                    DEFAULT 'Ativo',
                max_aulas_dia INTEGER NOT NULL
                    DEFAULT 6,
                ativo INTEGER NOT NULL
                    DEFAULT 1,
                observacoes TEXT
            );
            """)

        nome_horario_adicionado = _adicionar_coluna_se_ausente(
            conexao,
            "professores",
            "nome_horario",
            "TEXT NOT NULL DEFAULT ''",
        )

        _adicionar_coluna_se_ausente(
            conexao,
            "professores",
            "tipo",
            "TEXT NOT NULL DEFAULT 'Professor base'",
        )

        situacao_adicionada = _adicionar_coluna_se_ausente(
            conexao,
            "professores",
            "situacao",
            "TEXT NOT NULL DEFAULT 'Ativo'",
        )

        _adicionar_coluna_se_ausente(
            conexao,
            "professores",
            "max_aulas_dia",
            "INTEGER NOT NULL DEFAULT 6",
        )

        _adicionar_coluna_se_ausente(
            conexao,
            "professores",
            "ativo",
            "INTEGER NOT NULL DEFAULT 1",
        )

        _adicionar_coluna_se_ausente(
            conexao,
            "professores",
            "observacoes",
            "TEXT",
        )

        if nome_horario_adicionado:
            cursor.execute("""
                UPDATE professores
                SET nome_horario = nome
                WHERE
                    nome_horario IS NULL
                    OR TRIM(nome_horario) = ''
                """)

        if situacao_adicionada:
            cursor.execute("""
                UPDATE professores
                SET situacao =
                    CASE
                        WHEN ativo = 1
                            THEN 'Ativo'
                        ELSE 'Inativo'
                    END
                """)

        # ==========================================================
        # TURMAS
        # ==========================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS turmas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL UNIQUE,
                nome TEXT NOT NULL,
                professor_base TEXT,
                situacao TEXT NOT NULL
                    DEFAULT 'Ativa',
                observacoes TEXT
            );
            """)

        # ==========================================================
        # LOTAÇÕES
        # ==========================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS lotacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                turma_id INTEGER NOT NULL,
                professor_id INTEGER NOT NULL,
                quantidade INTEGER NOT NULL,

                FOREIGN KEY (turma_id)
                    REFERENCES turmas(id)
                    ON UPDATE CASCADE
                    ON DELETE CASCADE,

                FOREIGN KEY (professor_id)
                    REFERENCES professores(id)
                    ON UPDATE CASCADE
                    ON DELETE CASCADE,

                CHECK (
                    quantidade > 0
                ),

                UNIQUE (
                    turma_id,
                    professor_id
                )
            );
            """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
                idx_lotacoes_turma
            ON lotacoes (
                turma_id
            );
            """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
                idx_lotacoes_professor
            ON lotacoes (
                professor_id
            );
            """)

        # ==========================================================
        # RESTRIÇÕES DE DISPONIBILIDADE
        # ==========================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS restricoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                professor_id INTEGER NOT NULL,
                dia_semana TEXT NOT NULL,
                aula_inicial INTEGER NOT NULL,
                aula_final INTEGER NOT NULL,
                disponivel INTEGER NOT NULL DEFAULT 1,

                FOREIGN KEY (professor_id)
                    REFERENCES professores(id)
                    ON UPDATE CASCADE
                    ON DELETE CASCADE,

                CHECK (
                    dia_semana IN (
                        'SEG',
                        'TER',
                        'QUA',
                        'QUI',
                        'SEX'
                    )
                ),

                CHECK (
                    aula_inicial BETWEEN 1 AND 7
                ),

                CHECK (
                    aula_final BETWEEN 1 AND 7
                ),

                CHECK (
                    aula_final >= aula_inicial
                ),

                CHECK (
                    disponivel IN (0, 1)
                ),

                UNIQUE (
                    professor_id,
                    dia_semana,
                    aula_inicial,
                    aula_final
                )
            );
            """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
                idx_restricoes_professor
            ON restricoes (
                professor_id
            );
            """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
                idx_restricoes_professor_dia
            ON restricoes (
                professor_id,
                dia_semana
            );
            """)

        conexao.commit()

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()
