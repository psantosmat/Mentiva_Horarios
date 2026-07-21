"""
Auditoria das cargas horárias da escola.
"""

from collections import defaultdict


class AuditorCargas:
    """
    Realiza a auditoria das lotações oficiais.
    """

    CARGA_TURMA = 35

    @classmethod
    def auditar(cls, lotacoes):
        """
        Audita as lotações da escola.

        Retorna um dicionário contendo:
            sucesso
            erros
            avisos
            dados
        """

        erros = []
        avisos = []

        carga_professores = defaultdict(int)

        total_aulas = 0

        # -----------------------------------
        # Auditoria das turmas
        # -----------------------------------

        for turma, lotacao in lotacoes.items():

            carga_turma = sum(lotacao.values())

            total_aulas += carga_turma

            if carga_turma != cls.CARGA_TURMA:
                erros.append(
                    (
                        f"Turma {turma}: "
                        f"{carga_turma} aulas "
                        f"(esperado {cls.CARGA_TURMA})."
                    )
                )

            for professor, carga in lotacao.items():
                carga_professores[professor] += carga

        # -----------------------------------
        # Total geral
        # -----------------------------------

        if len(lotacoes) != 10:
            erros.append(
                f"Foram encontradas {len(lotacoes)} turmas "
                "(esperado 10)."
            )

        if total_aulas != 350:
            erros.append(
                f"Total de aulas = {total_aulas} "
                "(esperado 350)."
            )

        return {
            "sucesso": len(erros) == 0,
            "erros": erros,
            "avisos": avisos,
            "dados": {
                "turmas": len(lotacoes),
                "aulas": total_aulas,
                "professores": dict(
                    sorted(carga_professores.items())
                ),
            },
        }