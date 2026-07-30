"""
Importa as turmas oficiais para o banco.
"""

from dados.turmas import TURMAS
from database.conexao import ConexaoBanco


def executar() -> None:
    """
    Insere ou atualiza as turmas oficiais.
    """

    conexao = ConexaoBanco.obter_conexao()

    try:
        cursor = conexao.cursor()

        for codigo, dados in TURMAS.items():
            codigo_normalizado = codigo.strip().upper()
            nome = dados["nome"].strip()
            professor_base = dados["base"].strip()

            registro = cursor.execute(
                """
                SELECT id
                FROM turmas
                WHERE UPPER(TRIM(codigo)) = ?
                """,
                (codigo_normalizado,),
            ).fetchone()

            if registro is None:
                cursor.execute(
                    """
                    INSERT INTO turmas (
                        codigo,
                        nome,
                        professor_base,
                        situacao,
                        observacoes
                    )
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        codigo_normalizado,
                        nome,
                        professor_base,
                        "Ativa",
                        None,
                    ),
                )

            else:
                cursor.execute(
                    """
                    UPDATE turmas
                    SET
                        nome = ?,
                        professor_base = ?,
                        situacao = ?
                    WHERE id = ?
                    """,
                    (
                        nome,
                        professor_base,
                        "Ativa",
                        registro["id"],
                    ),
                )

        conexao.commit()

        print(f"Turmas importadas com sucesso: " f"{len(TURMAS)}.")

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


if __name__ == "__main__":
    executar()
