"""
Repositório responsável pelas definições de restrições.
"""

from typing import Any

from dados.restricoes import RESTRICOES
from modelos import Restricao

from .base_repository import BaseRepository

RestricaoSolver = dict[str, Any]
RegrasProfessor = dict[str, Any]


class RestricaoRepository(BaseRepository[Restricao]):
    """
    Responsável pela persistência e tradução das restrições.

    As disponibilidades são armazenadas no SQLite.

    O método listar() converte os dados para o formato
    utilizado atualmente pelo solver.
    """

    DIAS = [
        "SEG",
        "TER",
        "QUA",
        "QUI",
        "SEX",
    ]

    AULAS_PP = range(1, 5)
    AULAS_SP = range(5, 8)
    TODAS_AULAS = range(1, 8)

    NOMES_DIAS = {
        "segunda": "SEG",
        "terca": "TER",
        "quarta": "QUA",
        "quinta": "QUI",
        "sexta": "SEX",
    }

    # ==========================================================
    # CONVERSÃO DE REGISTROS
    # ==========================================================

    @staticmethod
    def _converter_registro(
        registro,
    ) -> Restricao | None:
        """
        Converte um registro do banco em Restricao.
        """

        if registro is None:
            return None

        return Restricao(
            id=registro["id"],
            professor_id=registro["professor_id"],
            dia_semana=registro["dia_semana"],
            aula_inicial=registro["aula_inicial"],
            aula_final=registro["aula_final"],
            disponivel=bool(registro["disponivel"]),
        )

    # ==========================================================
    # CRUD
    # ==========================================================

    def salvar(
        self,
        restricao: Restricao,
    ) -> Restricao:
        """
        Insere uma nova restrição no banco.
        """

        sql = """
            INSERT INTO restricoes (
                professor_id,
                dia_semana,
                aula_inicial,
                aula_final,
                disponivel
            )
            VALUES (?, ?, ?, ?, ?)
        """

        self.executar(
            sql,
            (
                restricao.professor_id,
                restricao.dia_semana,
                restricao.aula_inicial,
                restricao.aula_final,
                int(restricao.disponivel),
            ),
        )

        restricao.id = self.ultimo_id

        return restricao

    def atualizar(
        self,
        restricao: Restricao,
    ) -> Restricao:
        """
        Atualiza uma restrição existente.
        """

        if restricao.id is None:
            raise ValueError("Não é possível atualizar uma " "restrição sem ID.")

        sql = """
            UPDATE restricoes
            SET
                professor_id = ?,
                dia_semana = ?,
                aula_inicial = ?,
                aula_final = ?,
                disponivel = ?
            WHERE id = ?
        """

        self.executar(
            sql,
            (
                restricao.professor_id,
                restricao.dia_semana,
                restricao.aula_inicial,
                restricao.aula_final,
                int(restricao.disponivel),
                restricao.id,
            ),
        )

        return restricao

    def excluir(
        self,
        restricao_id: int,
    ) -> bool:
        """
        Exclui uma restrição pelo ID.
        """

        cursor = self.executar(
            """
            DELETE FROM restricoes
            WHERE id = ?
            """,
            (restricao_id,),
        )

        return cursor.rowcount > 0

    def excluir_por_professor(
        self,
        professor_id: int,
    ) -> int:
        """
        Exclui todas as restrições de um professor.

        Retorna a quantidade de registros excluídos.
        """

        cursor = self.executar(
            """
            DELETE FROM restricoes
            WHERE professor_id = ?
            """,
            (professor_id,),
        )

        return cursor.rowcount

    def buscar_por_id(
        self,
        restricao_id: int,
    ) -> Restricao | None:
        """
        Localiza uma restrição pelo ID.
        """

        registro = self.buscar_um(
            """
            SELECT
                id,
                professor_id,
                dia_semana,
                aula_inicial,
                aula_final,
                disponivel
            FROM restricoes
            WHERE id = ?
            """,
            (restricao_id,),
        )

        return self._converter_registro(registro)

    def listar_por_professor(
        self,
        professor_id: int,
    ) -> list[Restricao]:
        """
        Lista as restrições cadastradas para um professor.
        """

        registros = self.buscar_todos(
            """
            SELECT
                id,
                professor_id,
                dia_semana,
                aula_inicial,
                aula_final,
                disponivel
            FROM restricoes
            WHERE professor_id = ?
            ORDER BY
                CASE dia_semana
                    WHEN 'SEG' THEN 1
                    WHEN 'TER' THEN 2
                    WHEN 'QUA' THEN 3
                    WHEN 'QUI' THEN 4
                    WHEN 'SEX' THEN 5
                    ELSE 6
                END,
                aula_inicial,
                aula_final
            """,
            (professor_id,),
        )

        resultado: list[Restricao] = []

        for registro in registros:
            restricao = self._converter_registro(registro)

            if restricao is not None:
                resultado.append(restricao)

        return resultado

    def listar_todas_entidades(
        self,
    ) -> list[Restricao]:
        """
        Lista todas as restrições persistidas no banco.
        """

        registros = self.buscar_todos("""
            SELECT
                id,
                professor_id,
                dia_semana,
                aula_inicial,
                aula_final,
                disponivel
            FROM restricoes
            ORDER BY
                professor_id,
                CASE dia_semana
                    WHEN 'SEG' THEN 1
                    WHEN 'TER' THEN 2
                    WHEN 'QUA' THEN 3
                    WHEN 'QUI' THEN 4
                    WHEN 'SEX' THEN 5
                    ELSE 6
                END,
                aula_inicial,
                aula_final
            """)

        resultado: list[Restricao] = []

        for registro in registros:
            restricao = self._converter_registro(registro)

            if restricao is not None:
                resultado.append(restricao)

        return resultado

    # ==========================================================
    # SALVAMENTO EM LOTE
    # ==========================================================

    def substituir_restricoes_professor(
        self,
        professor_id: int,
        restricoes: list[Restricao],
    ) -> list[Restricao]:
        """
        Substitui, em uma única transação, todas as
        restrições de um professor.
        """

        if professor_id <= 0:
            raise ValueError("O professor informado é inválido.")

        for restricao in restricoes:
            if restricao.professor_id != professor_id:
                raise ValueError(
                    "Todas as restrições devem pertencer " "ao mesmo professor."
                )

        try:
            self._conexao.execute(
                """
                DELETE FROM restricoes
                WHERE professor_id = ?
                """,
                (professor_id,),
            )

            sql = """
                INSERT INTO restricoes (
                    professor_id,
                    dia_semana,
                    aula_inicial,
                    aula_final,
                    disponivel
                )
                VALUES (?, ?, ?, ?, ?)
            """

            for restricao in restricoes:
                cursor = self._conexao.execute(
                    sql,
                    (
                        restricao.professor_id,
                        restricao.dia_semana,
                        restricao.aula_inicial,
                        restricao.aula_final,
                        int(restricao.disponivel),
                    ),
                )

                restricao.id = cursor.lastrowid

            self._conexao.commit()

            return restricoes

        except Exception:
            self._conexao.rollback()
            raise

    def substituir_por_professor(
        self,
        professor_id: int,
        restricoes: list[Restricao],
    ) -> list[Restricao]:
        """
        Método de compatibilidade utilizado pelo
        RestricaoService.
        """

        return self.substituir_restricoes_professor(
            professor_id,
            restricoes,
        )

    def substituir_horarios_disponiveis(
        self,
        professor_id: int,
        horarios: set[tuple[str, int]],
    ) -> list[Restricao]:
        """
        Substitui as restrições de um professor usando
        um conjunto de horários disponíveis.

        Cada horário é armazenado como uma restrição
        individual.
        """

        restricoes: list[Restricao] = []

        for dia, aula in sorted(
            horarios,
            key=lambda item: (
                self.DIAS.index(item[0]),
                item[1],
            ),
        ):
            self.validar_dia(dia)

            if aula not in self.TODAS_AULAS:
                raise ValueError(f"Aula inválida: {aula}.")

            restricoes.append(
                Restricao(
                    professor_id=professor_id,
                    dia_semana=dia,
                    aula_inicial=aula,
                    aula_final=aula,
                    disponivel=True,
                )
            )

        return self.substituir_restricoes_professor(
            professor_id,
            restricoes,
        )

    # ==========================================================
    # FORMATO UTILIZADO PELO SOLVER
    # ==========================================================

    @staticmethod
    def pp_base(
        minimo: int = 12,
        maximo: int = 16,
    ) -> RestricaoSolver:
        """
        Cria uma restrição de quantidade de aulas no PP.
        """

        if minimo < 0:
            raise ValueError("O mínimo de aulas no PP não pode " "ser negativo.")

        if maximo < minimo:
            raise ValueError(
                "O máximo de aulas no PP não pode ser " "menor que o mínimo."
            )

        return {
            "tipo": "pp_base",
            "minimo": minimo,
            "maximo": maximo,
        }

    @staticmethod
    def disponibilidade(
        horarios: set[tuple[str, int]],
    ) -> RestricaoSolver:
        """
        Cria uma restrição de disponibilidade
        no formato do solver.
        """

        return {
            "tipo": "disponibilidade",
            "horarios": horarios,
        }

    @staticmethod
    def maximo_diario(
        maximo: int,
    ) -> RestricaoSolver:
        """
        Cria uma restrição de máximo diário.
        """

        if maximo <= 0:
            raise ValueError("O máximo diário deve ser maior que zero.")

        return {
            "tipo": "maximo_diario",
            "maximo": maximo,
        }

    # ==========================================================
    # CONVERSÃO DE PERÍODOS LEGADOS
    # ==========================================================

    @classmethod
    def obter_aulas_periodo(
        cls,
        periodo: str | None,
    ) -> range:
        """
        Retorna as aulas correspondentes ao período.
        """

        if periodo is None:
            return cls.TODAS_AULAS

        periodo_normalizado = periodo.strip().upper()

        if periodo_normalizado == "PP":
            return cls.AULAS_PP

        if periodo_normalizado == "SP":
            return cls.AULAS_SP

        if periodo_normalizado in (
            "PP_SP",
            "TODAS",
            "INTEGRAL",
            "DIA_TODO",
        ):
            return cls.TODAS_AULAS

        raise ValueError("Período de disponibilidade " f"desconhecido: {periodo}.")

    @classmethod
    def validar_dia(
        cls,
        dia: str,
    ) -> None:
        """
        Valida a sigla de um dia letivo.
        """

        if dia not in cls.DIAS:
            raise ValueError("Dia de disponibilidade " f"desconhecido: {dia}.")

    @classmethod
    def adicionar_horarios(
        cls,
        horarios: set[tuple[str, int]],
        dia: str,
        periodo: str | None,
    ) -> None:
        """
        Adiciona horários de um dia e período.
        """

        cls.validar_dia(dia)

        for aula in cls.obter_aulas_periodo(periodo):
            horarios.add(
                (
                    dia,
                    aula,
                )
            )

    @classmethod
    def criar_horarios_disponiveis(
        cls,
        regras: RegrasProfessor,
    ) -> set[tuple[str, int]]:
        """
        Converte as regras legadas em horários permitidos.
        """

        periodo_geral = regras.get("periodo")
        dias_gerais = regras.get("dias")

        regras_por_dia = {
            nome_dia: regras[nome_dia]
            for nome_dia in cls.NOMES_DIAS
            if nome_dia in regras
        }

        horarios: set[tuple[str, int]] = set()

        if dias_gerais is not None:
            for dia in dias_gerais:
                cls.adicionar_horarios(
                    horarios,
                    dia,
                    periodo_geral,
                )

        elif periodo_geral is not None:
            for dia in cls.DIAS:
                cls.adicionar_horarios(
                    horarios,
                    dia,
                    periodo_geral,
                )

        elif regras_por_dia:
            for nome_dia, periodo in regras_por_dia.items():
                if periodo is False:
                    continue

                dia = cls.NOMES_DIAS[nome_dia]

                cls.adicionar_horarios(
                    horarios,
                    dia,
                    periodo,
                )

        for nome_dia, periodo in regras_por_dia.items():
            dia = cls.NOMES_DIAS[nome_dia]

            horarios = {horario for horario in horarios if horario[0] != dia}

            if periodo is False:
                continue

            cls.adicionar_horarios(
                horarios,
                dia,
                periodo,
            )

        return horarios

    # ==========================================================
    # LEITURA DO SQLITE PARA O SOLVER
    # ==========================================================

    def _buscar_professores_ativos(
        self,
    ):
        """
        Retorna os professores ativos usados pelo solver.
        """

        return self.buscar_todos("""
            SELECT
                id,
                nome,
                nome_horario,
                tipo,
                max_aulas_dia
            FROM professores
            WHERE ativo = 1
            ORDER BY nome
            """)

    def _criar_horarios_do_banco(
        self,
        restricoes: list[Restricao],
    ) -> set[tuple[str, int]]:
        """
        Converte as restrições persistidas em um conjunto
        de horários disponíveis.

        Quando existem registros disponíveis, eles formam
        a base da disponibilidade.

        Registros indisponíveis são removidos dessa base.
        """

        disponiveis = [restricao for restricao in restricoes if restricao.disponivel]

        indisponiveis = [
            restricao for restricao in restricoes if not restricao.disponivel
        ]

        if disponiveis:
            horarios: set[tuple[str, int]] = set()
        else:
            horarios = {(dia, aula) for dia in self.DIAS for aula in self.TODAS_AULAS}

        for restricao in disponiveis:
            for aula in restricao.listar_aulas():
                horarios.add(
                    (
                        restricao.dia_semana,
                        aula,
                    )
                )

        for restricao in indisponiveis:
            for aula in restricao.listar_aulas():
                horarios.discard(
                    (
                        restricao.dia_semana,
                        aula,
                    )
                )

        return horarios

    def _listar_para_solver(
        self,
    ) -> dict[str, list[RestricaoSolver]]:
        """
        Monta todas as restrições no formato esperado
        pelo solver.
        """

        resultado: dict[
            str,
            list[RestricaoSolver],
        ] = {}

        professores = self._buscar_professores_ativos()

        print("\nPROFESSORES ATIVOS")
        print("=" * 60)

        for p in professores:
            print(
                p["id"],
                p["nome"],
                p["nome_horario"],
            )

        print("=" * 60)

        for registro_professor in professores:
            professor_id = registro_professor["id"]

            nome_horario = (
                registro_professor["nome_horario"] or registro_professor["nome"]
            )

            nome_horario = nome_horario.strip()

            regras_legadas = RESTRICOES.get(
                nome_horario,
                {},
            )

            restricoes_professor: list[RestricaoSolver] = []

            # ----------------------------------------------
            # PP mínimo e máximo
            # ----------------------------------------------
            # Temporariamente continuam no arquivo legado,
            # pois ainda não existem colunas próprias
            # no banco de dados.

            if "pp_min" in regras_legadas:
                minimo = regras_legadas["pp_min"]

                maximo = regras_legadas.get(
                    "pp_max",
                    minimo,
                )

                restricoes_professor.append(
                    self.pp_base(
                        minimo=minimo,
                        maximo=maximo,
                    )
                )

            # ----------------------------------------------
            # Máximo diário
            # ----------------------------------------------

            maximo_dia = registro_professor["max_aulas_dia"]

            if maximo_dia is not None:
                restricoes_professor.append(self.maximo_diario(int(maximo_dia)))

            # ----------------------------------------------
            # Disponibilidade
            # ----------------------------------------------

            restricoes_banco = self.listar_por_professor(professor_id)

            print(
                f"ID={professor_id} "
                f"Nome={registro_professor['nome']} "
                f"Restrições={len(restricoes_banco)}"
            )

            print(f"{nome_horario}: " f"{len(restricoes_banco)} restrição(ões)")

            if restricoes_banco:
                horarios = self._criar_horarios_do_banco(restricoes_banco)

                print()
                print(nome_horario)
                print(sorted(horarios))
                print(f"TOTAL = {len(horarios)}")
                print()

                restricoes_professor.append(self.disponibilidade(horarios))

            else:
                possui_disponibilidade_legada = any(
                    chave in regras_legadas
                    for chave in (
                        "dias",
                        "periodo",
                        "segunda",
                        "terca",
                        "quarta",
                        "quinta",
                        "sexta",
                    )
                )

                if possui_disponibilidade_legada:
                    horarios = self.criar_horarios_disponiveis(regras_legadas)

                    restricoes_professor.append(self.disponibilidade(horarios))

            if restricoes_professor:
                resultado[nome_horario] = restricoes_professor

        # Professores que ainda estejam apenas no arquivo
        # legado continuam disponíveis durante a migração.

        nomes_banco_normalizados = {
            nome.strip().casefold()
            for nome in resultado
        }

        for professor, regras in RESTRICOES.items():
            if professor.strip().casefold() in nomes_banco_normalizados:
                continue

            restricoes_professor: list[RestricaoSolver] = []

            if "pp_min" in regras:
                minimo = regras["pp_min"]

                maximo = regras.get(
                    "pp_max",
                    minimo,
                )

                restricoes_professor.append(
                    self.pp_base(
                        minimo=minimo,
                        maximo=maximo,
                    )
                )

            if "maximo_dia" in regras:
                restricoes_professor.append(self.maximo_diario(regras["maximo_dia"]))

            possui_disponibilidade = any(
                chave in regras
                for chave in (
                    "dias",
                    "periodo",
                    "segunda",
                    "terca",
                    "quarta",
                    "quinta",
                    "sexta",
                )
            )

            if possui_disponibilidade:
                horarios = self.criar_horarios_disponiveis(regras)

                restricoes_professor.append(self.disponibilidade(horarios))

            if restricoes_professor:
                resultado[professor] = restricoes_professor

        return resultado

    @classmethod
    def listar(
        cls,
    ) -> dict[str, list[RestricaoSolver]]:
        """
        Retorna as restrições no formato esperado
        pelo solver.

        O método permanece como classmethod para preservar
        chamadas existentes como:

            RestricaoRepository.listar()
        """

        with cls() as repository:
            return repository._listar_para_solver()
