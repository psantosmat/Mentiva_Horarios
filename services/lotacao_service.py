"""
Regras de negócio da entidade Lotacao.
"""

from modelos.lotacao import Lotacao
from repository.lotacao_repository import (
    LotacaoRepository,
)

from .base_service import BaseService


class LotacaoService(BaseService[Lotacao]):
    """
    Serviço responsável pelas regras de negócio
    relacionadas às lotações dos professores.
    """

    CARGA_PADRAO_TURMA = 35

    def __init__(self) -> None:
        super().__init__(LotacaoRepository())

    @staticmethod
    def _normalizar_turma(
        turma: str,
    ) -> str:
        """
        Normaliza o código da turma.
        """

        turma_normalizada = turma.strip().upper()

        if not turma_normalizada:
            raise ValueError("Informe a turma.")

        return turma_normalizada

    @staticmethod
    def _normalizar_professor(
        professor: str,
    ) -> str:
        """
        Normaliza o nome do professor.
        """

        professor_normalizado = professor.strip()

        if not professor_normalizado:
            raise ValueError("Informe o professor.")

        return professor_normalizado

    @staticmethod
    def _validar_quantidade(
        quantidade: int,
    ) -> None:
        """
        Valida a quantidade de aulas.
        """

        if not isinstance(
            quantidade,
            int,
        ):
            raise ValueError("A quantidade de aulas deve " "ser um número inteiro.")

        if quantidade <= 0:
            raise ValueError("A quantidade de aulas deve " "ser maior que zero.")

        if quantidade > 35:
            raise ValueError("A quantidade de aulas não pode " "ser maior que 35.")

    def salvar(
        self,
        lotacao: Lotacao,
    ) -> Lotacao:
        """
        Salva ou atualiza uma lotação.
        """

        lotacao.turma = self._normalizar_turma(lotacao.turma)

        lotacao.professor = self._normalizar_professor(lotacao.professor)

        self._validar_quantidade(lotacao.quantidade)

        return self._repository.salvar(lotacao)

    def atualizar_quantidade(
        self,
        turma: str,
        professor: str,
        quantidade: int,
    ) -> Lotacao:
        """
        Atualiza a quantidade de aulas de um
        professor em uma turma.
        """

        turma = self._normalizar_turma(turma)

        professor = self._normalizar_professor(professor)

        self._validar_quantidade(quantidade)

        lotacao = Lotacao(
            turma=turma,
            professor=professor,
            quantidade=quantidade,
        )

        return self._repository.salvar(lotacao)

    def excluir(
        self,
        turma: str,
        professor: str,
    ) -> bool:
        """
        Exclui a lotação de um professor
        em uma turma.
        """

        turma = self._normalizar_turma(turma)

        professor = self._normalizar_professor(professor)

        lotacao = self._repository.buscar(
            turma,
            professor,
        )

        if lotacao is None:
            raise ValueError("A lotação informada não foi " "encontrada.")

        return self._repository.excluir(
            turma,
            professor,
        )

    def buscar(
        self,
        turma: str,
        professor: str,
    ) -> Lotacao | None:
        """
        Busca a lotação de um professor
        em uma turma.
        """

        turma = self._normalizar_turma(turma)

        professor = self._normalizar_professor(professor)

        return self._repository.buscar(
            turma,
            professor,
        )

    def listar(
        self,
    ) -> list[Lotacao]:
        """
        Lista todas as lotações.
        """

        return self._repository.listar()

    def listar_por_turma(
        self,
        turma: str,
    ) -> list[Lotacao]:
        """
        Lista as lotações de uma turma.
        """

        turma = self._normalizar_turma(turma)

        return self._repository.listar_por_turma(turma)

    def listar_por_professor(
        self,
        professor: str,
    ) -> list[Lotacao]:
        """
        Lista as lotações de um professor.
        """

        professor = self._normalizar_professor(professor)

        return self._repository.listar_por_professor(professor)

    def calcular_total_turma(
        self,
        turma: str,
    ) -> int:
        """
        Calcula o total de aulas distribuídas
        em uma turma.
        """

        turma = self._normalizar_turma(turma)

        return self._repository.calcular_total_turma(turma)

    def calcular_total_professor(
        self,
        professor: str,
    ) -> int:
        """
        Calcula o total de aulas distribuídas
        para um professor.
        """

        professor = self._normalizar_professor(professor)

        return self._repository.calcular_total_professor(professor)

    def validar_carga_turma(
        self,
        turma: str,
        carga_esperada: int = (CARGA_PADRAO_TURMA),
    ) -> None:
        """
        Valida a carga horária de uma turma.
        """

        turma = self._normalizar_turma(turma)

        if carga_esperada <= 0:
            raise ValueError("A carga esperada deve ser " "maior que zero.")

        total = self._repository.calcular_total_turma(turma)

        if total != carga_esperada:
            raise ValueError(
                f"A turma {turma} possui "
                f"{total} aulas. "
                f"O esperado é "
                f"{carga_esperada}."
            )

    def validar_cargas(
        self,
        carga_esperada: int = (CARGA_PADRAO_TURMA),
    ) -> None:
        """
        Valida a carga horária de todas
        as turmas ativas.
        """

        if carga_esperada <= 0:
            raise ValueError("A carga esperada deve ser " "maior que zero.")

        self._repository.validar_cargas(carga_esperada)

    def obter_lotacao_solver(
        self,
        turma: str,
    ) -> dict[str, int]:
        """
        Retorna a lotação de uma turma no
        formato utilizado pelo solver.
        """

        turma = self._normalizar_turma(turma)

        lotacao = self._repository.lotacao_solver(turma)

        if not lotacao:
            raise ValueError(f"A turma {turma} não possui " "lotações cadastradas.")

        return lotacao

    def obter_lotacoes_para_geracao(
        self,
        validar: bool = True,
    ) -> dict[
        str,
        dict[str, int],
    ]:
        """
        Retorna todas as lotações no formato
        utilizado pelo gerador de horários.
        """

        if validar:
            self.validar_cargas()

        lotacoes = self._repository.lotacoes_solver()

        if not lotacoes:
            raise ValueError("Não existem lotações " "cadastradas.")

        return lotacoes

    def listar_restricoes(
        self,
    ) -> dict:
        """
        Retorna as restrições especiais
        utilizadas pelo gerador.
        """

        return self._repository.listar_restricoes()
