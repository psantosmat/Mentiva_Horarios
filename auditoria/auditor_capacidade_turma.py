"""
Auditoria da capacidade por turma.
"""

from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.contexto import ContextoAuditoria
from auditoria.modelos import AuditoriaResultado


class AuditorCapacidadeTurma:
    """
    Verifica, para cada turma, se existe quantidade
    suficiente de horários disponíveis para cada professor.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ) -> None:
        self.contexto = contexto

    def auditar(self) -> AuditoriaResultado:
        """
        Executa a auditoria.
        """
        resultado = AuditoriaResultado(nome="Capacidade turma")

        consulta = ConsultaRestricoes()

        detalhes: list[dict] = []

        total_horarios = len(self.contexto.horarios_semanais())

        for turma in sorted(self.contexto.lotacoes):

            lotacao = self.contexto.lotacoes[turma]

            professores = []

            for professor, carga in sorted(lotacao.items()):

                possui_disponibilidade = any(
                    restricao["tipo"] == "disponibilidade"
                    for restricao in consulta.restricoes(professor)
                )

                if possui_disponibilidade:
                    quantidade = len(consulta.horarios(professor))
                else:
                    quantidade = total_horarios

                suficiente = quantidade >= carga

                professores.append(
                    {
                        "professor": professor,
                        "carga": carga,
                        "horarios_disponiveis": (quantidade),
                        "suficiente": (suficiente),
                    }
                )

                if not suficiente:

                    deficit = carga - quantidade

                    resultado.adicionar_erro(
                        titulo=(f"{professor} - {turma}"),
                        descricao=(
                            f"A turma necessita de "
                            f"{carga} aula(s), "
                            f"mas existem apenas "
                            f"{quantidade} horário(s) "
                            f"disponíveis para este "
                            f"professor. "
                            f"Déficit: {deficit}."
                        ),
                    )

            detalhes.append(
                {
                    "turma": turma,
                    "professores": professores,
                }
            )

        resultado.adicionar_info(
            f"Turmas auditadas: " f"{len(self.contexto.lotacoes)}."
        )

        resultado.adicionar_info(
            f"Horários semanais considerados: " f"{total_horarios}."
        )

        resultado.dados = {
            "detalhes": detalhes,
            "total_turmas": len(self.contexto.lotacoes),
            "total_horarios_semanais": (total_horarios),
        }

        return resultado
