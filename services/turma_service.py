"""
Regras de negócio da entidade Turma.
"""

from modelos import Turma
from repository import TurmaRepository

from .base_service import BaseService


class TurmaService(
    BaseService[Turma]
):
    """
    Serviço responsável pelas regras de negócio
    relacionadas às turmas.
    """

    def __init__(self):
        super().__init__(
            TurmaRepository()
        )

    def salvar(
        self,
        turma: Turma,
    ) -> Turma:
        """
        Salva ou atualiza uma turma.
        """

        turma.codigo = turma.codigo.strip().upper()
        turma.nome = turma.nome.strip()

        if not turma.codigo:
            raise ValueError(
                "Informe o código da turma."
            )

        if not turma.nome:
            raise ValueError(
                "Informe o nome da turma."
            )

        existente = (
            self._repository
            .buscar_por_codigo(
                turma.codigo
            )
        )

        if (
            existente
            and existente.id != turma.id
        ):
            raise ValueError(
                "Já existe uma turma com este código."
            )

        if turma.eh_novo:
            return self._repository.salvar(
                turma
            )

        return self._repository.atualizar(
            turma
        )

    def excluir(
        self,
        turma_id: int,
    ) -> bool:
        """
        Exclui uma turma.
        """

        return self._repository.excluir(
            turma_id
        )

    def listar(
        self,
        apenas_ativas: bool = False,
    ) -> list[Turma]:
        """
        Lista as turmas.
        """

        return self._repository.listar(
            apenas_ativas
        )

    def buscar_por_id(
        self,
        turma_id: int,
    ) -> Turma | None:
        """
        Busca uma turma pelo ID.
        """

        return self._repository.buscar_por_id(
            turma_id
        )