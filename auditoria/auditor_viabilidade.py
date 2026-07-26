"""
Auditor principal de viabilidade.

Responsável por coordenar as auditorias executadas
antes da geração do horário escolar.
"""

from auditoria.auditor_carga import AuditorCarga
from auditoria.contexto import ContextoAuditoria
from auditoria.modelos import AuditoriaResultado
from auditoria.auditor_disponibilidade import AuditorDisponibilidade
from auditoria.auditor_lotacoes import AuditorLotacoes
from auditoria.auditor_professores import AuditorProfessores
from auditoria.auditor_dias import AuditorDias

from auditoria.auditor_capacidade_professor import (
    AuditorCapacidadeProfessor,
)
from auditoria.auditor_capacidade_turma import (
    AuditorCapacidadeTurma,
)

class AuditorViabilidade:
    """
    Orquestrador da auditoria de viabilidade.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ):
        self.contexto = contexto

    def auditar(
        self,
    ) -> dict[str, AuditoriaResultado]:
        """
        Executa as auditorias disponíveis.

        Returns
        -------
        dict[str, AuditoriaResultado]
            Resultados organizados por auditor.
        """

        return {
            "carga": AuditorCarga(self.contexto).auditar(),
            "disponibilidade": AuditorDisponibilidade(self.contexto).auditar(),
            "dias": AuditorDias(self.contexto).auditar(),
            "professores": AuditorProfessores(self.contexto).auditar(),
            "lotacoes": AuditorLotacoes(self.contexto).auditar(),
            "capacidade_professor": AuditorCapacidadeProfessor(self.contexto).auditar(),
            "capacidade_turma": AuditorCapacidadeTurma(self.contexto).auditar(),
        }

    def modelo_viavel(
        self,
        resultados: dict[
            str,
            AuditoriaResultado,
        ],
    ) -> bool:
        """
        Informa se todas as auditorias foram aprovadas.
        """

        return all(resultado.ok for resultado in resultados.values())
