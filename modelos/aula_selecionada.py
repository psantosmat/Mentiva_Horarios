"""
Modelo que representa uma aula selecionada
na grade de horários.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class AulaSelecionada:
    """
    Representa uma posição da grade de horários.
    """

    turma: str
    dia: str
    aula: int
    professor: str
