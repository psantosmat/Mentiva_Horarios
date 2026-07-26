"""
Auditoria das lotações (professor × turma).
"""

from auditoria.base import AuditorBase
from auditoria.modelos import AuditoriaResultado


class AuditorLotacoes(AuditorBase):

    nome = "Lotações"

    def auditar(self):

        resultado = AuditoriaResultado(self.nome)

        total_turmas = len(self.contexto.lotacoes)
        total_lotacoes = 0

        for turma, professores in self.contexto.lotacoes.items():

            if not professores:
                resultado.adicionar_aviso(
                    titulo=f"{turma}",
                    descricao="Turma sem professores lotados.",
                )
                continue

            total_lotacoes += len(professores)

        resultado.adicionar_info(f"Turmas auditadas: {total_turmas}.")

        resultado.adicionar_info(f"Lotações auditadas: {total_lotacoes}.")

        return resultado
