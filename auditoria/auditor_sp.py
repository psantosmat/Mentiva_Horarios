"""
Auditoria das restrições de SP.
"""

from auditoria.base import AuditorBase
from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.modelos import AuditoriaResultado


class AuditorSP(AuditorBase):
    """
    Verifica a viabilidade das restrições de SP.
    """

    @property
    def nome(self):
        return "SP"

    def auditar(self):

        resultado = AuditoriaResultado(self.nome)
        consulta = ConsultaRestricoes()

        for professor in self.contexto.professores:

            horarios = consulta.horarios_sp(professor)

            if len(horarios) == 0:

                resultado.adicionar_erro(
                    "Sem disponibilidade em SP",
                    (
                        f"O professor '{professor}' não possui "
                        "nenhum horário disponível no período SP."
                    ),
                )

        return resultado
