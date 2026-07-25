"""
Regras do motor de conflitos.
"""

from .choque import RegraChoque
from .disponibilidade import RegraDisponibilidade
from .maximo_diario import RegraMaximoDiario
from .professor_base import RegraProfessorBase

__all__ = [
    "RegraDisponibilidade",
    "RegraProfessorBase",
    "RegraChoque",
    "RegraMaximoDiario",
]
