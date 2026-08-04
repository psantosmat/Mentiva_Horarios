"""
Módulo responsável pelo diagnóstico
de viabilidade e qualidade dos horários.
"""

from .modelos import (
    DiagnosticoItem,
    RelatorioDiagnostico,
)
from .motor import MotorDiagnostico
from .professor import DiagnosticoProfessor

__all__ = [
    "DiagnosticoItem",
    "RelatorioDiagnostico",
    "DiagnosticoProfessor",
    "MotorDiagnostico",
]
