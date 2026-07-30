"""
Modelos do Mentiva Horários.
"""

from .componente import Componente
from .entidade import Entidade
from .professor import Professor
from .turma import Turma
from .restricao import Restricao
from .aula_selecionada import AulaSelecionada
from modelos.lotacao import Lotacao

__all__ = [
    "Entidade",
    "Turma"
    "Restricao"
    "Componente",
    "Professor",
    "AulaSelecionada",
    "Lotacao"
]
