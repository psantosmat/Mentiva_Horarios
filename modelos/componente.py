"""
Modelo da entidade Componente.
"""

from dataclasses import dataclass

from .entidade import Entidade


@dataclass(slots=True)
class Componente(Entidade):
    """
    Representa um componente do sistema.
    """

    codigo: str = ""
    nome: str = ""
    cor: str | None = None
    ordem: int = 0
    ativo: bool = True