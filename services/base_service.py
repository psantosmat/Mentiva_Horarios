"""
Classe base para os serviços do sistema.
"""

from typing import Generic
from typing import TypeVar

from repository.base_repository import BaseRepository


T = TypeVar("T")


class BaseService(Generic[T]):
    """
    Classe base para todos os serviços.
    """

    def __init__(
        self,
        repository: BaseRepository[T],
    ) -> None:
        self._repository = repository

    def fechar(self) -> None:
        """
        Fecha os recursos utilizados pelo serviço.
        """

        self._repository.fechar()

    def __enter__(self):
        """
        Permite utilizar o serviço com o comando with.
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