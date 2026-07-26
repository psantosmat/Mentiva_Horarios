"""
Motor de sugestões inteligentes.
"""

from .modelos import (
    CategoriaSugestao,
    Sugestao,
)
from .heuristicas import HeuristicasSugestoes
from .motor_sugestoes import MotorSugestoes
from .priorizacao import PriorizadorSugestoes

__all__ = [
    "CategoriaSugestao",
    "Sugestao",
    "HeuristicasSugestoes",
    "MotorSugestoes",
    "PriorizadorSugestoes",
]
