"""
Serviço de geração de horários.
"""

from repository.lotacao_repository import LotacaoRepository
from solver.auditor import AuditorHorario
from solver.gerador import GeradorHorario
from solver.escola import GeradorEscola


class HorarioService:
    """
    Coordena a geração e a auditoria do horário.
    """

    @staticmethod
    def gerar_turma(codigo_turma: str):
        """
        Gera e audita o horário de uma turma.
        """
        lotacao = LotacaoRepository.lotacao_solver(
            codigo_turma
        )

        gerador = GeradorHorario(lotacao)
        grade = gerador.resolver()

        AuditorHorario.validar_grade(
            grade=grade,
            lotacao=lotacao,
        )

        return grade
    
    @staticmethod
    def gerar_escola():
        """
        Gera e audita os horários de toda a escola.
        """
        lotacoes = LotacaoRepository.lotacoes_solver()

        gerador = GeradorEscola(lotacoes)
        grades = gerador.resolver()

        for turma, grade in grades.items():
            AuditorHorario.validar_grade(
                grade=grade,
                lotacao=lotacoes[turma],
            )

        return grades