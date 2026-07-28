"""
Operadores de movimentos utilizados pela Busca Local.
"""

from .compactacao_blocos import (
    MovimentoCompactacaoBlocos,
)
from .troca_dentro_turma import (
    Movimento,
    MovimentoNulo,
    MovimentoTrocaDentroTurma,
)

__all__ = [
    "Movimento",
    "MovimentoNulo",
    "MovimentoTrocaDentroTurma",
    "MovimentoCompactacaoBlocos",
]
