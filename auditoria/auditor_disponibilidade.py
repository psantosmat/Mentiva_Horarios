"""
Auditoria de disponibilidade dos professores.
"""

from auditoria.base import AuditorBase
from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.modelos import AuditoriaResultado


class AuditorDisponibilidade(AuditorBase):
    """
    Verifica se cada professor possui horários suficientes
    para cumprir sua carga semanal.
    """

    @property
    def nome(self):
        return "Disponibilidade"

    def auditar(self):

        resultado = AuditoriaResultado(self.nome)
        consulta = ConsultaRestricoes()

        for professor, carga in self.contexto.professores.items():

            horarios = consulta.horarios(professor)

            if not horarios:
                continue

            if len(horarios) < carga:

                resultado.adicionar_erro(
                    "Disponibilidade insuficiente",
                    (
                        f"O professor '{professor}' possui apenas "
                        f"{len(horarios)} horários disponíveis, "
                        f"mas necessita de {carga} aulas semanais."
                    ),
                )

        return resultado
