"""
Controller do cadastro de professores.
"""

from modelos import Professor
from services import ProfessorService


class ProfessorController:
    """
    Faz a comunicação entre a interface e o
    serviço de professores.
    """

    def __init__(self) -> None:
        self._service = ProfessorService()

    def salvar(
        self,
        nome: str,
        nome_horario: str,
        matricula: str | None,
        carga_horaria: int,
        tipo: str,
        situacao: str,
        max_aulas_dia: int,
        ativo: bool = True,
        observacoes: str | None = None,
        professor_id: int | None = None,
    ) -> Professor:
        """
        Cadastra ou atualiza um professor.
        """

        professor = Professor(
            id=professor_id,
            nome=nome,
            nome_horario=nome_horario,
            matricula=matricula,
            carga_horaria=carga_horaria,
            tipo=tipo,
            situacao=situacao,
            max_aulas_dia=max_aulas_dia,
            ativo=ativo,
            observacoes=observacoes,
        )

        return self._service.salvar(professor)

    def listar(
        self,
        apenas_ativos: bool = False,
    ) -> list[Professor]:
        """
        Lista os professores cadastrados.
        """

        return self._service.listar(
            apenas_ativos
        )

    def buscar_por_id(
        self,
        professor_id: int,
    ) -> Professor | None:
        """
        Localiza um professor pelo ID.
        """

        if professor_id <= 0:
            raise ValueError(
                "ID do professor inválido."
            )

        return self._service.buscar_por_id(
            professor_id
        )

    def excluir(
        self,
        professor_id: int,
    ) -> bool:
        """
        Exclui um professor pelo ID.
        """

        if professor_id <= 0:
            raise ValueError(
                "ID do professor inválido."
            )

        professor = self.buscar_por_id(
            professor_id
        )

        if professor is None:
            raise ValueError(
                "Professor não encontrado."
            )

        return self._service.excluir(
            professor_id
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