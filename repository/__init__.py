"""
Repositórios do Mentiva Horários.
"""

from .base_repository import BaseRepository
from .professor_repository import (
    ProfessorRepository,
)
from .turma_repository import TurmaRepository

__all__ = [
    "BaseRepository",
    "ProfessorRepository",
]