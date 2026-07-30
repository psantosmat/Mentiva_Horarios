"""
Repositório da entidade Turma.
"""

from modelos import Turma

from .base_repository import BaseRepository


class TurmaRepository(
    BaseRepository[Turma]
):
    """
    Responsável pela persistência de turmas.
    """

    @staticmethod
    def _converter_registro(
        registro,
    ) -> Turma | None:
        """
        Converte um registro do banco em Turma.
        """

        if registro is None:
            return None

        return Turma(
            id=registro["id"],
            codigo=registro["codigo"],
            nome=registro["nome"],
            professor_base=registro[
                "professor_base"
            ],
            situacao=registro["situacao"],
            observacoes=registro[
                "observacoes"
            ],
        )

    def salvar(
        self,
        turma: Turma,
    ) -> Turma:
        """
        Insere uma nova turma no banco.
        """

        sql = """
            INSERT INTO turmas (
                codigo,
                nome,
                professor_base,
                situacao,
                observacoes
            )
            VALUES (?, ?, ?, ?, ?)
        """

        self.executar(
            sql,
            (
                turma.codigo,
                turma.nome,
                turma.professor_base,
                turma.situacao,
                turma.observacoes,
            ),
        )

        turma.id = self.ultimo_id

        return turma

    def atualizar(
        self,
        turma: Turma,
    ) -> Turma:
        """
        Atualiza uma turma existente.
        """

        if turma.id is None:
            raise ValueError(
                "Não é possível atualizar "
                "uma turma sem ID."
            )

        sql = """
            UPDATE turmas
            SET
                codigo = ?,
                nome = ?,
                professor_base = ?,
                situacao = ?,
                observacoes = ?
            WHERE id = ?
        """

        self.executar(
            sql,
            (
                turma.codigo,
                turma.nome,
                turma.professor_base,
                turma.situacao,
                turma.observacoes,
                turma.id,
            ),
        )

        return turma

    def excluir(
        self,
        turma_id: int,
    ) -> bool:
        """
        Exclui uma turma pelo ID.
        """

        cursor = self.executar(
            """
            DELETE FROM turmas
            WHERE id = ?
            """,
            (turma_id,),
        )

        return cursor.rowcount > 0

    def buscar_por_id(
        self,
        turma_id: int,
    ) -> Turma | None:
        """
        Localiza uma turma pelo ID.
        """

        registro = self.buscar_um(
            """
            SELECT
                id,
                codigo,
                nome,
                professor_base,
                situacao,
                observacoes
            FROM turmas
            WHERE id = ?
            """,
            (turma_id,),
        )

        return self._converter_registro(
            registro
        )

    def buscar_por_codigo(
        self,
        codigo: str,
    ) -> Turma | None:
        """
        Localiza uma turma pelo código.
        """

        registro = self.buscar_um(
            """
            SELECT
                id,
                codigo,
                nome,
                professor_base,
                situacao,
                observacoes
            FROM turmas
            WHERE codigo = ?
            """,
            (codigo,),
        )

        return self._converter_registro(
            registro
        )

    def listar(
        self,
        apenas_ativas: bool = False,
    ) -> list[Turma]:
        """
        Lista as turmas cadastradas.
        """

        sql = """
            SELECT
                id,
                codigo,
                nome,
                professor_base,
                situacao,
                observacoes
            FROM turmas
        """

        parametros = ()

        if apenas_ativas:
            sql += """
                WHERE UPPER(TRIM(situacao)) = ?
            """
            parametros = ("ATIVA",)

        sql += """
            ORDER BY codigo
        """

        registros = self.buscar_todos(
            sql,
            parametros,
        )

        return [
            turma
            for registro in registros
            if (
                turma :=
                self._converter_registro(
                    registro
                )
            ) is not None
        ]