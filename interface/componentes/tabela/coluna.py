"""
Modelo de definição de uma coluna da tabela.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Coluna:
    """
    Define uma coluna da tabela.
    """

    titulo: str
    campo: str
    largura: int = 120
    alinhamento: str = "center"
    expansivel: bool = False
    visivel: bool = True
