"""
Modelo da entidade Professor.
"""

from dataclasses import dataclass

from .entidade import Entidade


@dataclass(slots=True)
class Professor(Entidade):
    """
    Representa um professor cadastrado no sistema.
    """

    nome: str = ""
    nome_horario: str = ""
    matricula: str | None = None
    carga_horaria: int = 20
    tipo: str = "Professor base"
    situacao: str = "Ativo"
    max_aulas_dia: int = 6
    ativo: bool = True
    observacoes: str | None = None