"""
Auditoria dos professores.
"""

from auditoria.base import AuditorBase
from auditoria.modelos import AuditoriaResultado


class AuditorProfessores(AuditorBase):
    """
    Valida o cadastro e a carga dos professores.
    """

    @property
    def nome(self):
        return "Professores"

    def auditar(self):

        resultado = AuditoriaResultado(self.nome)

        professores = self.contexto.professores

        for professor, carga in professores.items():

            if carga <= 0:
                resultado.adicionar_erro(
                    f"{professor}: carga horária inválida ({carga})."
                )

        return resultado
