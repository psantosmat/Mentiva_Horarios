"""
Teste do auditor das grades geradas para a escola.
"""

from dados.lotacoes import LOTACOES
from solver.auditor import AuditorHorario
from solver.escola import GeradorEscola


def executar() -> None:
    gerador = GeradorEscola(
        lotacoes=LOTACOES,
    )

    grades = gerador.resolver()

    for turma, lotacao in LOTACOES.items():
        grade = grades[turma]

        AuditorHorario.validar_grade(
            grade=grade,
            lotacao=lotacao,
            maximo=20,
        )

        print(f"Grade da turma {turma} auditada com sucesso.")

    AuditorHorario.validar_pp_professor_base(
        grade=grades["2B"],
        professor="Wagner",
        minimo=12,
        maximo=20,
    )

    print("Todas as grades foram auditadas com sucesso.")


if __name__ == "__main__":
    executar()
