"""
Diagnósticos inteligentes da grade.
"""

from .diagnostico_professor import (
    DiagnosticoProfessor,
)
from .estatisticas import (
    EstatisticasDiagnostico,
)
from .ranking_professores import (
    RankingProfessores,
)

__all__ = [
    "DiagnosticoProfessor",
    "EstatisticasDiagnostico",
]

__all__ += [
    "RankingProfessores",
]
