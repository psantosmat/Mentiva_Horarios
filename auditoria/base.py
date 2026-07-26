"""
Classe base para todos os auditores.
"""

from abc import ABC, abstractmethod

from auditoria.contexto import ContextoAuditoria
from auditoria.modelos import AuditoriaResultado


class AuditorBase(ABC):
    """
    Classe base para os auditores do sistema.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ):
        self.contexto = contexto

    @property
    @abstractmethod
    def nome(self) -> str:
        """
        Retorna o nome da auditoria.
        """
        raise NotImplementedError

    @abstractmethod
    def auditar(self) -> AuditoriaResultado:
        """
        Executa a auditoria.
        """
        raise NotImplementedError
