"""
Controller do cadastro de restrições.
"""

from modelos import Restricao
from services import RestricaoService


class RestricaoController:
    """
    Faz a comunicação entre a interface e o
    serviço de restrições.
    """

    def __init__(self) -> None:
        self._service = RestricaoService()

    def salvar(
        self,
        professor_id: int,
        dia_semana: str,
        aula_inicial: int,
        aula_final: int,
        disponivel: bool = True,
        restricao_id: int | None = None,
    ) -> Restricao:
        """
        Cadastra ou atualiza uma restrição.
        """

        restricao = Restricao(
            id=restricao_id,
            professor_id=professor_id,
            dia_semana=dia_semana,
            aula_inicial=aula_inicial,
            aula_final=aula_final,
            disponivel=disponivel,
        )

        return self._service.salvar(restricao)

    def salvar_disponibilidade(
        self,
        professor_id: int,
        disponibilidade: dict[
            str,
            dict[int, bool],
        ],
    ) -> None:
        """
        Salva a grade semanal de disponibilidade
        de um professor.
        """

        if professor_id <= 0:
            raise ValueError("ID do professor inválido.")

        self._service.salvar_disponibilidade(
            professor_id,
            disponibilidade,
        )

    def obter_disponibilidade(
        self,
        professor_id: int,
    ) -> dict[str, dict[int, bool]]:
        """
        Retorna a grade semanal de disponibilidade
        de um professor.
        """

        if professor_id <= 0:
            raise ValueError("ID do professor inválido.")

        return self._service.obter_disponibilidade(professor_id)

    def listar_por_professor(
        self,
        professor_id: int,
    ) -> list[Restricao]:
        """
        Lista as restrições de um professor.
        """

        if professor_id <= 0:
            raise ValueError("ID do professor inválido.")

        return self._service.listar_por_professor(professor_id)

    def buscar_por_id(
        self,
        restricao_id: int,
    ) -> Restricao | None:
        """
        Localiza uma restrição pelo ID.
        """

        if restricao_id <= 0:
            raise ValueError("ID da restrição inválido.")

        return self._service.buscar_por_id(restricao_id)

    def excluir(
        self,
        restricao_id: int,
    ) -> bool:
        """
        Exclui uma restrição pelo ID.
        """

        if restricao_id <= 0:
            raise ValueError("ID da restrição inválido.")

        restricao = self.buscar_por_id(restricao_id)

        if restricao is None:
            raise ValueError("Restrição não encontrada.")

        return self._service.excluir(restricao_id)

    def excluir_por_professor(
        self,
        professor_id: int,
    ) -> bool:
        """
        Exclui todas as restrições de um professor.
        """

        if professor_id <= 0:
            raise ValueError("ID do professor inválido.")

        return self._service.excluir_por_professor(professor_id)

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
