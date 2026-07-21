"""
Regras de negócio da entidade Professor.
"""

from modelos import Professor
from repository import ProfessorRepository

from .base_service import BaseService


class ProfessorService(
    BaseService[Professor]
):
    """
    Serviço responsável pelas regras de negócio
    relacionadas aos professores.
    """

    def __init__(self):
        super().__init__(
            ProfessorRepository()
        )

    def salvar(
        self,
        professor: Professor,
    ) -> Professor:
        """
        Salva ou atualiza um professor.
        """

        professor.nome = professor.nome.strip()

        if not professor.nome:
            raise ValueError(
                "Informe o nome do professor."
            )

        if professor.carga_horaria <= 0:
            raise ValueError(
                "Carga horária inválida."
            )

        if professor.max_aulas_dia <= 0:
            raise ValueError(
                "Máximo de aulas por dia inválido."
            )

        if professor.matricula:
            existente = (
                self._repository
                .buscar_por_matricula(
                    professor.matricula
                )
            )

            if (
                existente
                and existente.id != professor.id
            ):
                raise ValueError(
                    "Já existe um professor com esta matrícula."
                )

        if professor.eh_novo:
            return self._repository.salvar(
                professor
            )

        return self._repository.atualizar(
            professor
        )

    def excluir(
        self,
        professor_id: int,
    ) -> bool:
        """
        Exclui um professor.
        """

        return self._repository.excluir(
            professor_id
        )

    def listar(
        self,
        apenas_ativos: bool = False,
    ) -> list[Professor]:
        """
        Lista professores.
        """

        return self._repository.listar(
            apenas_ativos
        )

    def buscar_por_id(
        self,
        professor_id: int,
    ) -> Professor | None:
        """
        Busca um professor pelo ID.
        """

        return self._repository.buscar_por_id(
            professor_id
        )