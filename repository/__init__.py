"""
Repositórios do Mentiva Horários.
"""

from .base_repository import BaseRepository
from .professor_repository import (
    ProfessorRepository,
)
from .turma_repository import TurmaRepository
from .restricao_repository import RestricaoRepository

__all__ = [
    "BaseRepository",
    "ProfessorRepository",
    "TurmaRepository",
    "RestricaoRepository",
]
