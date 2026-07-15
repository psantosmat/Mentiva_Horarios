"""
Teste do auditor de horários.
"""

from dados.lotacoes import LOTACOES
from solver.auditor import AuditorHorario
from solver.gerador import GeradorHorario


def executar() -> None:
    lotacao = LOTACOES["2B"]

    gerador = GeradorHorario(lotacao)
    grade = gerador.resolver()

    AuditorHorario.validar_grade(
        grade=grade,
        lotacao=lotacao,
    )

    AuditorHorario.validar_pp_professor_base(
        grade=grade,
        professor="Wagner",
        minimo=15,
        maximo=15,
    )

    print("Grade auditada com sucesso.")



if __name__ == "__main__":
    executar()