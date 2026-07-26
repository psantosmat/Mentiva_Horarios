"""
Auditoria da distribuição semanal dos professores.
"""

from auditoria.base import AuditorBase
from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.modelos import AuditoriaResultado


class AuditorDias(AuditorBase):

    @property
    def nome(self):
        return "Dias"

    def auditar(self):

        resultado = AuditoriaResultado(self.nome)
        consulta = ConsultaRestricoes()

        for professor, carga in self.contexto.professores.items():

            horarios = consulta.horarios(professor)

            if not horarios:
                continue

            dias = {dia for dia, _ in horarios}

            maximo = consulta.maximo_diario(professor) or 6

            capacidade = len(dias) * maximo

            if capacidade < carga:
                resultado.adicionar_erro(
                    f"{professor}: capacidade semanal "
                    f"({capacidade}) inferior à carga "
                    f"({carga})."
                )

        return resultado
