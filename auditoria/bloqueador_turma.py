"""
Aplica bloqueios na matriz de horários de uma turma.
"""

from auditoria.consulta_restricoes import ConsultaRestricoes


class BloqueadorTurma:
    """
    Aplica todas as restrições conhecidas na matriz.
    """

    def __init__(self, contexto):

        self.contexto = contexto
        self.consulta = ConsultaRestricoes()

    def aplicar(self, matriz, professor):

        self._bloquear_indisponibilidades(
            matriz,
            professor,
        )

    def _bloquear_indisponibilidades(
        self,
        matriz,
        professor,
    ):

        possui = any(
            r["tipo"] == "disponibilidade" for r in self.consulta.restricoes(professor)
        )

        if not possui:
            return

        horarios = self.consulta.horarios(professor)

        for dia in self.contexto.dias:
            for aula in self.contexto.aulas:

                if (dia, aula) not in horarios:

                    matriz.bloquear(
                        dia,
                        aula,
                        motivo="INDISPONIBILIDADE",
                        professor=professor,
                    )
