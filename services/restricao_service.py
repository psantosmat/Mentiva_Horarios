"""
Regras de negócio da entidade Restricao.
"""

from modelos import Restricao
from repository import RestricaoRepository

from .base_service import BaseService


class RestricaoService(BaseService[Restricao]):
    """
    Serviço responsável pelas regras de negócio
    relacionadas às restrições de disponibilidade
    dos professores.
    """

    DIAS_VALIDOS = (
        "SEG",
        "TER",
        "QUA",
        "QUI",
        "SEX",
    )

    PRIMEIRA_AULA = 1
    ULTIMA_AULA = 7

    def __init__(self):
        super().__init__(RestricaoRepository())

    def salvar(
        self,
        restricao: Restricao,
    ) -> Restricao:
        """
        Salva ou atualiza uma restrição.
        """

        self._validar(restricao)

        if restricao.id is None:
            return self._repository.salvar(restricao)

        return self._repository.atualizar(restricao)

    def substituir_disponibilidade(
        self,
        professor_id: int,
        restricoes: list[Restricao],
    ) -> None:
        """
        Substitui todas as restrições de disponibilidade
        de um professor.
        """

        if professor_id <= 0:
            raise ValueError("Professor inválido.")

        restricoes_validadas: list[Restricao] = []

        for restricao in restricoes:
            restricao.professor_id = professor_id

            self._validar(restricao)

            restricoes_validadas.append(restricao)

        self._repository.substituir_por_professor(
            professor_id,
            restricoes_validadas,
        )

    def listar_por_professor(
        self,
        professor_id: int,
    ) -> list[Restricao]:
        """
        Lista as restrições cadastradas para um professor.
        """

        if professor_id <= 0:
            raise ValueError("Professor inválido.")

        return self._repository.listar_por_professor(professor_id)

    def obter_disponibilidade(
        self,
        professor_id: int,
    ) -> dict[str, dict[int, bool]]:
        """
        Retorna a disponibilidade semanal do professor.

        O resultado possui o formato:

        {
            "segunda": {
                1: True,
                2: False,
            },
        }
        """

        restricoes = self.listar_por_professor(professor_id)

        disponibilidade = self._criar_grade_padrao()

        for restricao in restricoes:
            mapa_dias = {
                "SEG": "segunda",
                "TER": "terca",
                "QUA": "quarta",
                "QUI": "quinta",
                "SEX": "sexta",
            }

            dia_sigla = self._normalizar_dia(
                restricao.dia_semana
            )

            dia = mapa_dias[dia_sigla]

            for aula in range(
                restricao.aula_inicial,
                restricao.aula_final + 1,
            ):
                disponibilidade[dia][aula] = restricao.disponivel

        return disponibilidade

    def salvar_disponibilidade(
        self,
        professor_id: int,
        disponibilidade: dict[
            str,
            dict[int, bool],
        ],
    ) -> None:
        """
        Converte uma grade semanal em restrições e salva
        os dados do professor.
        """

        if professor_id <= 0:
            raise ValueError("Professor inválido.")

        restricoes: list[Restricao] = []

        mapa_dias = {
            "SEG": "segunda",
            "TER": "terca",
            "QUA": "quarta",
            "QUI": "quinta",
            "SEX": "sexta",
        }

        for dia in self.DIAS_VALIDOS:
            nome_dia = mapa_dias[dia]

            aulas = disponibilidade.get(
                nome_dia,
                {},
            )

            for aula in range(
                self.PRIMEIRA_AULA,
                self.ULTIMA_AULA + 1,
            ):
                disponivel = bool(aulas.get(aula, True))

                restricoes.append(
                    Restricao(
                        id=None,
                        professor_id=professor_id,
                        dia_semana=dia,
                        aula_inicial=aula,
                        aula_final=aula,
                        disponivel=disponivel,
                    )
                )

        self.substituir_disponibilidade(
            professor_id,
            restricoes,
        )

    def excluir(
        self,
        restricao_id: int,
    ) -> bool:
        """
        Exclui uma restrição pelo ID.
        """

        if restricao_id <= 0:
            raise ValueError("Restrição inválida.")

        return self._repository.excluir(restricao_id)

    def excluir_por_professor(
        self,
        professor_id: int,
    ) -> bool:
        """
        Exclui todas as restrições de um professor.
        """

        if professor_id <= 0:
            raise ValueError("Professor inválido.")

        return self._repository.excluir_por_professor(professor_id)

    def buscar_por_id(
        self,
        restricao_id: int,
    ) -> Restricao | None:
        """
        Busca uma restrição pelo ID.
        """

        if restricao_id <= 0:
            raise ValueError("Restrição inválida.")

        return self._repository.buscar_por_id(restricao_id)

    def _validar(
        self,
        restricao: Restricao,
    ) -> None:
        """
        Valida os dados de uma restrição.
        """

        if restricao.professor_id <= 0:
            raise ValueError("Professor inválido.")

        restricao.dia_semana = self._normalizar_dia(restricao.dia_semana)

        if (
            restricao.aula_inicial < self.PRIMEIRA_AULA
            or restricao.aula_inicial > self.ULTIMA_AULA
        ):
            raise ValueError("Aula inicial inválida.")

        if (
            restricao.aula_final < self.PRIMEIRA_AULA
            or restricao.aula_final > self.ULTIMA_AULA
        ):
            raise ValueError("Aula final inválida.")

        if restricao.aula_final < restricao.aula_inicial:
            raise ValueError("A aula final não pode ser anterior " "à aula inicial.")

    def _normalizar_dia(
        self,
        dia_semana: str,
    ) -> str:
        """
        Normaliza e valida o dia da semana.
        """

        dia = (
            dia_semana.strip()
            .lower()
            .replace("ç", "c")
            .replace("á", "a")
            .replace("ã", "a")
        )

        equivalencias = {
            "seg": "SEG",
            "segunda": "SEG",
            "segunda-feira": "SEG",
            "segunda feira": "SEG",

            "ter": "TER",
            "terca": "TER",
            "terça": "TER",
            "terca-feira": "TER",
            "terça-feira": "TER",
            "terca feira": "TER",
            "terça feira": "TER",

            "qua": "QUA",
            "quarta": "QUA",
            "quarta-feira": "QUA",
            "quarta feira": "QUA",

            "qui": "QUI",
            "quinta": "QUI",
            "quinta-feira": "QUI",
            "quinta feira": "QUI",

            "sex": "SEX",
            "sexta": "SEX",
            "sexta-feira": "SEX",
            "sexta feira": "SEX",
        }

        dia_normalizado = equivalencias.get(
            dia,
            dia_semana.strip().upper(),
        )

        if dia_normalizado not in self.DIAS_VALIDOS:
            raise ValueError(
                "Dia da semana inválido."
            )

        return dia_normalizado

    def _criar_grade_padrao(
        self,
    ) -> dict[str, dict[int, bool]]:
        """
        Cria uma grade semanal totalmente disponível.
        """

        mapa_dias = {
            "SEG": "segunda",
            "TER": "terca",
            "QUA": "quarta",
            "QUI": "quinta",
            "SEX": "sexta",
        }

        return {
            mapa_dias[dia]: {
                aula: True
                for aula in range(
                    self.PRIMEIRA_AULA,
                    self.ULTIMA_AULA + 1,
                )
            }
            for dia in self.DIAS_VALIDOS
        }