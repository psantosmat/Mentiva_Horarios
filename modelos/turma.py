"""
Modelo de Turma.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Turma:
    id: Optional[int] = None
    codigo: str = ""
    nome: str = ""
    professor_base: str = ""
    situacao: str = "Ativa"
    observacoes: str = ""

    @property
    def eh_novo(self) -> bool:
        return self.id is None

    def __str__(self) -> str:
        return self.nome