"""
Repositório das lotações.
"""

from modelos.lotacao import Lotacao

from .base_repository import BaseRepository


class LotacaoRepository(BaseRepository[Lotacao]):
    """
    Responsável pela persistência das lotações
    dos professores nas turmas.
    """

    @staticmethod
    def _converter_registro(
        registro,
    ) -> Lotacao | None:
        """
        Converte um registro do banco em Lotacao.
        """

        if registro is None:
            return None

        return Lotacao(
            turma=registro["turma"],
            professor=registro["professor"],
            quantidade=registro["quantidade"],
        )

    def salvar(
        self,
        lotacao: Lotacao,
    ) -> Lotacao:
        """
        Insere ou atualiza uma lotação.

        A combinação turma e professor identifica
        unicamente uma lotação.
        """

        self.executar(
            """
            INSERT INTO lotacoes (
                turma,
                professor,
                quantidade
            )
            VALUES (?, ?, ?)

            ON CONFLICT (
                turma,
                professor
            )
            DO UPDATE SET
                quantidade = excluded.quantidade
            """,
            (
                lotacao.turma,
                lotacao.professor,
                lotacao.quantidade,
            ),
        )

        return lotacao

    def buscar(
        self,
        turma: str,
        professor: str,
    ) -> Lotacao | None:
        """
        Localiza a lotação de um professor
        em uma turma.
        """

        registro = self.buscar_um(
            """
            SELECT
                turma,
                professor,
                quantidade
            FROM lotacoes
            WHERE
                UPPER(TRIM(turma)) = UPPER(TRIM(?))
                AND professor = ?
            """,
            (
                turma,
                professor,
            ),
        )

        return self._converter_registro(registro)

    def excluir(
        self,
        turma: str,
        professor: str,
    ) -> bool:
        """
        Exclui a lotação de um professor
        em uma turma.
        """

        cursor = self.executar(
            """
            DELETE FROM lotacoes
            WHERE
                UPPER(TRIM(turma)) = UPPER(TRIM(?))
                AND professor = ?
            """,
            (
                turma,
                professor,
            ),
        )

        return cursor.rowcount > 0

    def listar(
        self,
    ) -> list[Lotacao]:
        """
        Lista todas as lotações cadastradas.
        """

        registros = self.buscar_todos("""
            SELECT
                turma,
                professor,
                quantidade
            FROM lotacoes
            ORDER BY
                turma,
                professor
            """)

        return [
            lotacao
            for registro in registros
            if (lotacao := self._converter_registro(registro)) is not None
        ]

    def listar_por_turma(
        self,
        codigo_turma: str,
    ) -> list[Lotacao]:
        """
        Lista as lotações de uma turma.
        """

        registros = self.buscar_todos(
            """
            SELECT
                turma,
                professor,
                quantidade
            FROM lotacoes
            WHERE
                UPPER(TRIM(turma)) = UPPER(TRIM(?))
            ORDER BY
                quantidade DESC,
                professor
            """,
            (codigo_turma,),
        )

        return [
            lotacao
            for registro in registros
            if (lotacao := self._converter_registro(registro)) is not None
        ]

    def listar_por_professor(
        self,
        professor: str,
    ) -> list[Lotacao]:
        """
        Lista as lotações de um professor.
        """

        registros = self.buscar_todos(
            """
            SELECT
                turma,
                professor,
                quantidade
            FROM lotacoes
            WHERE professor = ?
            ORDER BY turma
            """,
            (professor,),
        )

        return [
            lotacao
            for registro in registros
            if (lotacao := self._converter_registro(registro)) is not None
        ]

    def calcular_total_turma(
        self,
        turma: str,
    ) -> int:
        """
        Calcula o total de aulas distribuídas
        em uma turma.
        """

        registro = self.buscar_um(
            """
            SELECT
                COALESCE(
                    SUM(quantidade),
                    0
                ) AS total
            FROM lotacoes
            WHERE
                UPPER(TRIM(turma)) = UPPER(TRIM(?))
            """,
            (turma,),
        )

        if registro is None:
            return 0

        return int(registro["total"])

    def calcular_total_professor(
        self,
        professor: str,
    ) -> int:
        """
        Calcula o total de aulas distribuídas
        para um professor.
        """

        registro = self.buscar_um(
            """
            SELECT
                COALESCE(
                    SUM(quantidade),
                    0
                ) AS total
            FROM lotacoes
            WHERE professor = ?
            """,
            (professor,),
        )

        if registro is None:
            return 0

        return int(registro["total"])

    def lotacao_solver(
        self,
        codigo_turma: str,
    ) -> dict[str, int]:
        """
        Retorna a lotação de uma turma no
        formato utilizado pelo solver.
        """

        lotacoes = self.listar_por_turma(codigo_turma)

        return {lotacao.professor: lotacao.quantidade for lotacao in lotacoes}

    def lotacoes_solver(
        self,
    ) -> dict[
        str,
        dict[str, int],
    ]:
        """
        Retorna todas as lotações no formato
        utilizado pelo gerador de horários.
        """

        resultado: dict[
            str,
            dict[str, int],
        ] = {}

        for lotacao in self.listar():
            if lotacao.turma not in resultado:
                resultado[lotacao.turma] = {}

            resultado[lotacao.turma][lotacao.professor] = lotacao.quantidade

        return resultado

    def validar_cargas(
        self,
        quantidade_aulas: int = 35,
    ) -> None:
        """
        Valida a carga semanal de todas
        as turmas ativas.
        """

        registros = self.buscar_todos("""
            SELECT
                t.codigo AS turma,
                COALESCE(
                    SUM(l.quantidade),
                    0
                ) AS total
            FROM turmas AS t

            LEFT JOIN lotacoes AS l
                ON UPPER(TRIM(l.turma))
                = UPPER(TRIM(t.codigo))

            WHERE
                UPPER(TRIM(t.situacao))
                IN ('ATIVA', 'ATIVO')

            GROUP BY
                t.codigo

            ORDER BY
                t.codigo
            """)

        erros: list[str] = []

        for registro in registros:
            turma = registro["turma"]
            total = int(registro["total"])

            if total != quantidade_aulas:
                erros.append(
                    f"{turma}: {total} aulas " f"(esperado: " f"{quantidade_aulas})"
                )

        if erros:
            detalhes = "\n".join(erros)

            raise ValueError(
                "Foram encontradas cargas " "horárias inválidas:\n" f"{detalhes}"
            )

    @staticmethod
    def listar_restricoes() -> dict:
        """
        Retorna as restrições especiais
        utilizadas pelo gerador.
        """

        from repository.restricao_repository import (
            RestricaoRepository,
        )

        return {
            "Wagner": [
                RestricaoRepository.pp_base(
                    minimo=15,
                    maximo=15,
                )
            ],
            "Luana": [
                RestricaoRepository.disponibilidade(
                    {
                        (
                            dia,
                            aula,
                        )
                        for dia in (
                            "SEG",
                            "TER",
                            "QUA",
                            "QUI",
                            "SEX",
                        )
                        for aula in range(
                            5,
                            8,
                        )
                    }
                )
            ],
            "Ademildo": [
                RestricaoRepository.disponibilidade(
                    {
                        ("SEG", 5),
                        ("SEG", 6),
                        ("SEG", 7),
                        ("TER", 5),
                        ("TER", 6),
                        ("TER", 7),
                        ("QUA", 5),
                        ("QUA", 6),
                        ("QUA", 7),
                    }
                )
            ],
        }
