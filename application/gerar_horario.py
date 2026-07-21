"""
Camada de aplicação para geração de horários.
"""

from services.horario_service import HorarioService


def gerar(codigo_turma: str):
    """
    Gera o horário de uma turma.
    """
    return HorarioService.gerar_turma(
        codigo_turma
    )

def gerar_escola():
    """
    Gera os horários de todas as turmas.
    """
    return HorarioService.gerar_escola()