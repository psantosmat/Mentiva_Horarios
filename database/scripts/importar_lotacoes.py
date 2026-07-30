"""
Importa as lotações oficiais para o banco.
"""

from dados.lotacoes import LOTACOES
from database.conexao import ConexaoBanco

CARGA_PADRAO_TURMA = 35


def _validar_lotacoes() -> None:
    """
    Valida as lotações antes da importação.
    """

    erros: list[str] = []

    for turma, professores in LOTACOES.items():
        if not professores:
            erros.append(f"{turma}: nenhuma lotação cadastrada.")
            continue

        total = sum(professores.values())

        if total != CARGA_PADRAO_TURMA:
            erros.append(
                f"{turma}: {total} aulas " f"(esperado: {CARGA_PADRAO_TURMA})."
            )

        for professor, quantidade in professores.items():
            if not professor.strip():
                erros.append(f"{turma}: professor sem nome.")

            if (
                not isinstance(quantidade, int)
                or quantidade <= 0
                or quantidade > CARGA_PADRAO_TURMA
            ):
                erros.append(
                    f"{turma} — {professor}: "
                    f"quantidade inválida "
                    f"({quantidade})."
                )

    if erros:
        raise ValueError("Foram encontradas lotações inválidas:\n" + "\n".join(erros))


def executar() -> None:
    """
    Importa as lotações oficiais.
    """

    _validar_lotacoes()

    conexao = ConexaoBanco.obter_conexao()

    try:
        cursor = conexao.cursor()

        turmas_banco = {
            registro["codigo"].strip().upper() for registro in cursor.execute("""
                SELECT codigo
                FROM turmas
                """).fetchall()
        }

        turmas_lotacoes = {turma.strip().upper() for turma in LOTACOES}

        turmas_ausentes = turmas_lotacoes - turmas_banco

        if turmas_ausentes:
            raise ValueError(
                "Existem lotações para turmas "
                "não cadastradas no banco: " + ", ".join(sorted(turmas_ausentes)) + "."
            )

        professores_banco = {registro["nome"].strip() for registro in cursor.execute("""
                SELECT nome
                FROM professores
                """).fetchall()}

        professores_lotacoes = {
            professor.strip()
            for professores in LOTACOES.values()
            for professor in professores
        }

        professores_ausentes = professores_lotacoes - professores_banco

        if professores_ausentes:
            raise ValueError(
                "Existem professores nas lotações "
                "que não estão cadastrados no banco: "
                + ", ".join(sorted(professores_ausentes))
                + "."
            )

        cursor.execute("""
            DELETE FROM lotacoes
            """)

        quantidade_registros = 0

        for turma, professores in LOTACOES.items():
            for professor, quantidade in professores.items():
                cursor.execute(
                    """
                    INSERT INTO lotacoes (
                        turma,
                        professor,
                        quantidade
                    )
                    VALUES (?, ?, ?)
                    """,
                    (
                        turma.strip().upper(),
                        professor.strip(),
                        quantidade,
                    ),
                )

                quantidade_registros += 1

        conexao.commit()

        print("Lotações importadas com sucesso: " f"{quantidade_registros} registros.")

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


if __name__ == "__main__":
    executar()
