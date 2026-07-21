"""
Classe base para todas as entidades do sistema.
"""

from dataclasses import asdict
from dataclasses import dataclass


@dataclass(slots=True)
class Entidade:
    """
    Classe base das entidades.
    """

    id: int | None = None

    def para_dicionario(self) -> dict:
        """
        Converte a entidade em um dicionário.
        """

        return asdict(self)

    @property
    def eh_novo(self) -> bool:
        """
        Indica se a entidade ainda não foi salva.
        """

        return self.id is None