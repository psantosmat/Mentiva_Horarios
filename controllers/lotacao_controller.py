"""
Controller do cadastro de lotações.
"""

from modelos import Lotacao
from services import LotacaoService


class LotacaoController:
    """
    Faz a comunicação entre a interface
    e o serviço de lotações.
    """

    def __init__(self) -> None:
        self._service = LotacaoService()

    def salvar(
        self,
        turma: str,
        professor: str,
        quantidade: int,
    ) -> Lotacao:
        """
        Cadastra ou atualiza uma lotação.
        """

        lotacao = Lotacao(
            turma=turma,
            professor=professor,
            quantidade=quantidade,
        )

        return self._service.salvar(lotacao)

    def excluir(
        self,
        turma: str,
        professor: str,
    ) -> bool:
        """
        Remove uma lotação.
        """

        return self._service.excluir(
            turma,
            professor,
        )

    def buscar(
        self,
        turma: str,
        professor: str,
    ) -> Lotacao | None:
        """
        Localiza uma lotação.
        """

        return self._service.buscar(
            turma,
            professor,
        )

    def listar(
        self,
    ) -> list[Lotacao]:
        """
        Lista todas as lotações.
        """

        return self._service.listar()

    def listar_por_turma(
        self,
        turma: str,
    ) -> list[Lotacao]:
        """
        Lista as lotações de uma turma.
        """

        return self._service.listar_por_turma(turma)

    def listar_por_professor(
        self,
        professor: str,
    ) -> list[Lotacao]:
        """
        Lista as lotações de um professor.
        """

        return self._service.listar_por_professor(professor)

    def calcular_total_turma(
        self,
        turma: str,
    ) -> int:
        """
        Calcula o total de aulas de uma turma.
        """

        return self._service.calcular_total_turma(turma)

    def calcular_total_professor(
        self,
        professor: str,
    ) -> int:
        """
        Calcula o total de aulas
        de um professor.
        """

        return self._service.calcular_total_professor(professor)

    def validar_cargas(
        self,
    ) -> None:
        """
        Valida as cargas horárias
        das turmas.
        """

        self._service.validar_cargas()

    def obter_lotacoes_para_geracao(
        self,
        validar: bool = True,
    ) -> dict[str, dict[str, int]]:
        """
        Retorna as lotações no formato
        esperado pelo gerador.
        """

        return self._service.obter_lotacoes_para_geracao(validar)

    def listar_restricoes(
        self,
    ) -> dict:
        """
        Retorna as restrições especiais
        do gerador.
        """

        return self._service.listar_restricoes()
