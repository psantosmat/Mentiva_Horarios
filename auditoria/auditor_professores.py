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
    def nome(self) -> str:
        return "Professores"

    def auditar(self) -> AuditoriaResultado:
        resultado = AuditoriaResultado(self.nome)

        professores = self.contexto.professores

        for professor, carga in professores.items():

            if carga <= 0:
                resultado.adicionar_erro(
                    "Carga horária inválida",
                    (
                        f"O professor '{professor}' possui "
                        f"carga horária inválida ({carga})."
                    ),
                )

        resultado.adicionar_info(f"Professores auditados: {len(professores)}.")

        return resultado
