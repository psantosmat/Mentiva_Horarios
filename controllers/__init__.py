"""
Controllers do Mentiva Horários.
"""

from .professor_controller import ProfessorController
from .restricao_controller import RestricaoController
from .turma_controller import TurmaController
from .lotacao_controller import (
    LotacaoController,
)

__all__ = [
    "ProfessorController",
    "RestricaoController",
    "TurmaController",
    "LotacaoController",
]
