"""
Auditoria das restrições de PP.
"""

from auditoria.base import AuditorBase
from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.modelos import AuditoriaResultado


class AuditorPP(AuditorBase):
    """
    Verifica a viabilidade das restrições de PP.
    """

    @property
    def nome(self):
        return "PP"

    def auditar(self):

        resultado = AuditoriaResultado(self.nome)
        consulta = ConsultaRestricoes()

        for professor in self.contexto.professores:

            minimo = consulta.pp_minimo(professor)

            if minimo is None:
                continue

            quantidade = len(
                consulta.horarios_pp(professor)
            )

            if quantidade < minimo:
                resultado.adicionar_erro(
                    titulo=f"{professor}: PP insuficiente",
                    descricao=(
                        f"Possui apenas {quantidade} horários "
                        f"de PP para um mínimo de {minimo}."
                    ),
                )

        return resultado
