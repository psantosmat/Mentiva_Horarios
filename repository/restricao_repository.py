"""
Repositório responsável pelas definições de restrições.
"""

from typing import Any

from dados.restricoes import RESTRICOES


Restricao = dict[str, Any]
RegrasProfessor = dict[str, Any]


class RestricaoRepository:
    """
    Converte as restrições oficiais para o formato do solver.

    Este repositório não aplica regras ao modelo matemático.
    Sua responsabilidade é apenas traduzir os dados oficiais
    para uma estrutura padronizada.
    """

    DIAS = ["SEG", "TER", "QUA", "QUI", "SEX"]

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

    @staticmethod
    def pp_base(
        minimo: int = 12,
        maximo: int = 16,
    ) -> Restricao:
        """
        Cria uma restrição de quantidade de aulas no PP.
        """
        if minimo < 0:
            raise ValueError(
                "O mínimo de aulas no PP não pode ser negativo."
            )

        if maximo < minimo:
            raise ValueError(
                "O máximo de aulas no PP não pode ser "
                "menor que o mínimo."
            )

        return {
            "tipo": "pp_base",
            "minimo": minimo,
            "maximo": maximo,
        }

    @staticmethod
    def disponibilidade(
        horarios: set[tuple[str, int]],
    ) -> Restricao:
        """
        Cria uma restrição de disponibilidade.
        """
        return {
            "tipo": "disponibilidade",
            "horarios": horarios,
        }

    @staticmethod
    def maximo_diario(
        maximo: int,
    ) -> Restricao:
        """
        Cria uma restrição de máximo diário específico.
        """
        if maximo <= 0:
            raise ValueError(
                "O máximo diário deve ser maior que zero."
            )

        return {
            "tipo": "maximo_diario",
            "maximo": maximo,
        }

    @classmethod
    def obter_aulas_periodo(
        cls,
        periodo: str | None,
    ) -> range:
        """
        Retorna as aulas correspondentes ao período informado.
        """

        if periodo is None:
            return cls.TODAS_AULAS

        periodo_normalizado = periodo.upper()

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

        raise ValueError(
            f"Período de disponibilidade desconhecido: {periodo}."
        )

    @classmethod
    def validar_dia(
        cls,
        dia: str,
    ) -> None:
        """
        Valida a sigla de um dia letivo.
        """
        if dia not in cls.DIAS:
            raise ValueError(
                f"Dia de disponibilidade desconhecido: {dia}."
            )

    @classmethod
    def adicionar_horarios(
        cls,
        horarios: set[tuple[str, int]],
        dia: str,
        periodo: str | None,
    ) -> None:
        """
        Adiciona ao conjunto os horários de um dia e período.
        """
        cls.validar_dia(dia)

        for aula in cls.obter_aulas_periodo(periodo):
            horarios.add((dia, aula))

    @classmethod
    def criar_horarios_disponiveis(
        cls,
        regras: RegrasProfessor,
    ) -> set[tuple[str, int]]:
        """
        Converte regras de dias e períodos em horários permitidos.

        As regras específicas de cada dia prevalecem sobre
        as regras gerais.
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

        # Regras específicas substituem a regra geral daquele dia.
        for nome_dia, periodo in regras_por_dia.items():
            dia = cls.NOMES_DIAS[nome_dia]

            horarios = {
                horario
                for horario in horarios
                if horario[0] != dia
            }

            if periodo is False:
                continue

            cls.adicionar_horarios(
                horarios,
                dia,
                periodo,
            )

        return horarios

    @classmethod
    def listar(cls) -> dict[str, list[Restricao]]:
        """
        Retorna as restrições padronizadas de cada professor.
        """
        resultado: dict[str, list[Restricao]] = {}

        for professor, regras in RESTRICOES.items():
            restricoes_professor: list[Restricao] = []

            if "pp_min" in regras:
                minimo = regras["pp_min"]
                maximo = regras.get(
                    "pp_max",
                    minimo,
                )

                restricoes_professor.append(
                    cls.pp_base(
                        minimo=minimo,
                        maximo=maximo,
                    )
                )

            if "maximo_dia" in regras:
                restricoes_professor.append(
                    cls.maximo_diario(
                        regras["maximo_dia"]
                    )
                )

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
                horarios = cls.criar_horarios_disponiveis(
                    regras
                )

                restricoes_professor.append(
                    cls.disponibilidade(
                        horarios
                    )
                )

            if restricoes_professor:
                resultado[professor] = (
                    restricoes_professor
                )

        return resultado