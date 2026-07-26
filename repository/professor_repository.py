"""
Repositório da entidade Professor.
"""

from modelos import Professor

from .base_repository import BaseRepository


class ProfessorRepository(BaseRepository[Professor]):
    """
    Responsável pela persistência de professores.
    """

    @staticmethod
    def _converter_registro(
        registro,
    ) -> Professor | None:
        """
        Converte um registro do banco em Professor.
        """

        if registro is None:
            return None

        return Professor(
            id=registro["id"],
            nome=registro["nome"],
            nome_horario=registro["nome_horario"],
            matricula=registro["matricula"],
            carga_horaria=registro["carga_horaria"],
            tipo=registro["tipo"],
            situacao=registro["situacao"],
            max_aulas_dia=registro["max_aulas_dia"],
            ativo=bool(registro["ativo"]),
            observacoes=registro["observacoes"],
        )

    def salvar(
        self,
        professor: Professor,
    ) -> Professor:
        """
        Insere um novo professor no banco.
        """

        sql = """
            INSERT INTO professores (
                nome,
                nome_horario,
                matricula,
                carga_horaria,
                tipo,
                situacao,
                max_aulas_dia,
                ativo,
                observacoes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        self.executar(
            sql,
            (
                professor.nome,
                professor.nome_horario,
                professor.matricula,
                professor.carga_horaria,
                professor.tipo,
                professor.situacao,
                professor.max_aulas_dia,
                int(professor.ativo),
                professor.observacoes,
            ),
        )

        professor.id = self.ultimo_id

        return professor

    def atualizar(
        self,
        professor: Professor,
    ) -> Professor:
        """
        Atualiza um professor existente.
        """

        if professor.id is None:
            raise ValueError("Não é possível atualizar " "um professor sem ID.")

        sql = """
            UPDATE professores
            SET
                nome = ?,
                nome_horario = ?,
                matricula = ?,
                carga_horaria = ?,
                tipo = ?,
                situacao = ?,
                max_aulas_dia = ?,
                ativo = ?,
                observacoes = ?
            WHERE id = ?
        """

        self.executar(
            sql,
            (
                professor.nome,
                professor.nome_horario,
                professor.matricula,
                professor.carga_horaria,
                professor.tipo,
                professor.situacao,
                professor.max_aulas_dia,
                int(professor.ativo),
                professor.observacoes,
                professor.id,
            ),
        )

        return professor

    def excluir(
        self,
        professor_id: int,
    ) -> bool:
        """
        Exclui um professor pelo ID.
        """

        cursor = self.executar(
            """
            DELETE FROM professores
            WHERE id = ?
            """,
            (professor_id,),
        )

        return cursor.rowcount > 0

    def buscar_por_id(
        self,
        professor_id: int,
    ) -> Professor | None:
        """
        Localiza um professor pelo ID.
        """

        registro = self.buscar_um(
            """
            SELECT
                id,
                nome,
                nome_horario,
                matricula,
                carga_horaria,
                tipo,
                situacao,
                max_aulas_dia,
                ativo,
                observacoes
            FROM professores
            WHERE id = ?
            """,
            (professor_id,),
        )

        return self._converter_registro(registro)

    def buscar_por_matricula(
        self,
        matricula: str,
    ) -> Professor | None:
        """
        Localiza um professor pela matrícula.
        """

        registro = self.buscar_um(
            """
            SELECT
                id,
                nome,
                nome_horario,
                matricula,
                carga_horaria,
                tipo,
                situacao,
                max_aulas_dia,
                ativo,
                observacoes
            FROM professores
            WHERE matricula = ?
            """,
            (matricula,),
        )

        return self._converter_registro(registro)

    def listar(
        self,
        apenas_ativos: bool = False,
    ) -> list[Professor]:
        """
        Lista os professores cadastrados.
        """

        sql = """
            SELECT
                id,
                nome,
                nome_horario,
                matricula,
                carga_horaria,
                tipo,
                situacao,
                max_aulas_dia,
                ativo,
                observacoes
            FROM professores
        """

        parametros = ()

        if apenas_ativos:
            sql += " WHERE ativo = ?"
            parametros = (1,)

        sql += " ORDER BY nome"

        registros = self.buscar_todos(
            sql,
            parametros,
        )

        return [
            professor
            for registro in registros
            if (professor := self._converter_registro(registro)) is not None
        ]
