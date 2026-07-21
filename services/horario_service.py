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

        totais = {}

        for lotacao in lotacoes.values():
            for professor, carga in lotacao.items():
                totais[professor] = (
                    totais.get(professor, 0) + carga
                )

        print("\n=== CARGA TOTAL DOS PROFESSORES ===")

        for professor in sorted(totais):
            print(f"{professor:15} {totais[professor]:2}")

        gerador = GeradorEscola(lotacoes)
        grades = gerador.resolver()

        return grades