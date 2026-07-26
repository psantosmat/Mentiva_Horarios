"""
Modelos do Motor de Sugestões.
"""

from dataclasses import dataclass
from enum import Enum


class CategoriaSugestao(Enum):
    """
    Categoria da sugestão.
    """

    DISPONIBILIDADE = "Disponibilidade"

    PROFESSOR_BASE = "Professor-base"

    CHOQUE = "Choque"

    MAXIMO_DIARIO = "Máximo diário"

    GERAL = "Geral"


@dataclass(slots=True)
class Sugestao:
    """
    Representa uma sugestão produzida pelo
    Motor de Sugestões.
    """

    descricao: str

    categoria: CategoriaSugestao

    prioridade: int

    impacto: float
