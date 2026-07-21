"""
Controller do cadastro de turmas.
"""

from modelos import Turma
from services import TurmaService


class TurmaController:
    """
    Faz a comunicação entre a interface e o
    serviço de turmas.
    """

    def __init__(self) -> None:
        self._service = TurmaService()

    def salvar(
        self,
        codigo: str,
        nome: str,
        professor_base: str,
        situacao: str,
        observacoes: str | None = None,
        turma_id: int | None = None,
    ) -> Turma:
        """
        Cadastra ou atualiza uma turma.
        """

        turma = Turma(
            id=turma_id,
            codigo=codigo,
            nome=nome,
            professor_base=professor_base,
            situacao=situacao,
            observacoes=observacoes or "",
        )

        return self._service.salvar(turma)

    def listar(
        self,
        apenas_ativas: bool = False,
    ) -> list[Turma]:
        """
        Lista as turmas cadastradas.
        """

        return self._service.listar(
            apenas_ativas
        )

    def buscar_por_id(
        self,
        turma_id: int,
    ) -> Turma | None:
        """
        Localiza uma turma pelo ID.
        """

        if turma_id <= 0:
            raise ValueError(
                "ID da turma inválido."
            )

        return self._service.buscar_por_id(
            turma_id
        )

    def excluir(
        self,
        turma_id: int,
    ) -> bool:
        """
        Exclui uma turma pelo ID.
        """

        if turma_id <= 0:
            raise ValueError(
                "ID da turma inválido."
            )

        turma = self.buscar_por_id(
            turma_id
        )

        if turma is None:
            raise ValueError(
                "Turma não encontrada."
            )

        return self._service.excluir(
            turma_id
        )

    def fechar(self) -> None:
        """
        Fecha os recursos utilizados pelo controller.
        """

        self._service.fechar()

    def __enter__(self):
        """
        Permite utilizar o controller com with.
        """

        return self

    def __exit__(
        self,
        tipo_erro,
        valor_erro,
        rastreamento,
    ) -> None:
        """
        Fecha os recursos ao sair do bloco with.
        """

        self.fechar()